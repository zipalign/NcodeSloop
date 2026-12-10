import argparse, csv, html, json, math, re, shutil, sqlite3, sys
from pathlib import Path
from datetime import datetime, timezone

IMAGE_EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.heic'}
VIDEO_EXTS = {'.mp4', '.mov', '.3gp', '.mkv', '.webm'}
AUDIO_EXTS = {'.mp3', '.opus', '.ogg', '.m4a', '.aac', '.wav', '.amr'}
DOC_EXTS = {'.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt', '.zip', '.vcf'}
AUDIO_MIME_MAP = {
    '.mp3': 'audio/mpeg',
    '.m4a': 'audio/mp4',
    '.aac': 'audio/aac',
    '.wav': 'audio/wav',
    '.ogg': 'audio/ogg',
    '.opus': 'audio/ogg; codecs=opus',
    '.amr': 'audio/amr',
}

INTERNAL_FALLBACK_MAP = {
    '\ue40d': '😘',
    '\ue11a': '🐱',
    '\ue042': '🎺',
}


def load_emoji_map(map_path):
    mapping = dict(INTERNAL_FALLBACK_MAP)
    p = Path(map_path) if map_path else None
    if p and p.exists():
        with open(p, 'r', encoding='utf-8') as f:
            external = json.load(f)
        mapping.update(external)
        mapping.update(INTERNAL_FALLBACK_MAP)
    return mapping


def normalize_legacy_emoji(text, emoji_map):
    if not text:
        return text
    return ''.join(emoji_map.get(ch, ch) for ch in text)


def table_cols(cur, table):
    return [r[1] for r in cur.execute(f'PRAGMA table_info({table})').fetchall()]


def has_table(cur, table):
    row = cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,)).fetchone()
    return row is not None


def is_private_jid(raw):
    return bool(raw) and raw.endswith('@s.whatsapp.net')


def is_group_jid(raw):
    return bool(raw) and raw.endswith('@g.us')


def list_groups(db_path, out_csv='gruppi_whatsapp.csv'):
    con = sqlite3.connect(str(db_path))
    cur = con.cursor()
    rows = cur.execute(
        "SELECT c._id, j.raw_string, c.subject "
        "FROM chat c JOIN jid j ON c.jid_row_id = j._id "
        "WHERE j.raw_string LIKE '%@g.us' ORDER BY c._id"
    ).fetchall()
    con.close()
    with open(out_csv, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.writer(f)
        w.writerow(['chat_id', 'chat_jid', 'group_name'])
        w.writerows(rows)
    enc = sys.stdout.encoding or 'utf-8'
    print('chat_id\tchat_jid\tgroup_name')
    for chat_id, jid, name in rows:
        line = f'{chat_id}\t{jid}\t{name or ""}'
        print(line.encode(enc, 'replace').decode(enc))
    print(f'\n{len(rows)} gruppi trovati. Elenco salvato in {out_csv}')


def find_jid_for_phone(cur, phone_digits):
    exact_private = cur.execute(
        "SELECT _id, raw_string FROM jid WHERE raw_string = ? LIMIT 1",
        (f'{phone_digits}@s.whatsapp.net',)
    ).fetchone()
    if exact_private:
        return exact_private

    rows = cur.execute(
        "SELECT _id, raw_string FROM jid WHERE raw_string LIKE ? ORDER BY _id",
        (f'%{phone_digits}%',)
    ).fetchall()
    if not rows:
        raise RuntimeError(f'Nessun jid trovato per il numero {phone_digits}')

    private_rows = [row for row in rows if is_private_jid(row[1])]
    if private_rows:
        return private_rows[0]

    non_group_rows = [row for row in rows if not is_group_jid(row[1])]
    if non_group_rows:
        return non_group_rows[0]

    raise RuntimeError(f'Nessun jid privato trovato per il numero {phone_digits}; trovati solo gruppi o identificatori non compatibili')


def find_jid_exact(cur, raw_jid):
    row = cur.execute('SELECT _id, raw_string FROM jid WHERE raw_string = ? LIMIT 1', (raw_jid,)).fetchone()
    if not row:
        raise RuntimeError(f'JID non trovato: {raw_jid}')
    return row


def resolve_chat_row_id(cur, jid_id):
    row = cur.execute('SELECT _id FROM chat WHERE jid_row_id = ? ORDER BY _id LIMIT 1', (jid_id,)).fetchone()
    if row:
        return row[0], 'direct'
    if has_table(cur, 'jid_map'):
        cols = table_cols(cur, 'jid_map')
        if 'jid_row_id' in cols and 'lid_row_id' in cols:
            map_row = cur.execute('SELECT lid_row_id FROM jid_map WHERE jid_row_id = ? ORDER BY lid_row_id LIMIT 1', (jid_id,)).fetchone()
            if map_row:
                lid_row_id = map_row[0]
                row = cur.execute('SELECT _id FROM chat WHERE jid_row_id = ? ORDER BY _id LIMIT 1', (lid_row_id,)).fetchone()
                if row:
                    return row[0], 'jid_map'
    return None, None


def find_group_subject(cur, chat_row_id):
    cols = table_cols(cur, 'chat') if has_table(cur, 'chat') else []
    if 'subject' not in cols:
        return None
    row = cur.execute('SELECT subject FROM chat WHERE _id = ? LIMIT 1', (chat_row_id,)).fetchone()
    return row[0] if row and row[0] else None


def get_sender_label(cur, sender_jid_row_id, jid_cache):
    if not sender_jid_row_id:
        return None
    if sender_jid_row_id in jid_cache:
        return jid_cache[sender_jid_row_id]
    row = cur.execute('SELECT raw_string FROM jid WHERE _id = ? LIMIT 1', (sender_jid_row_id,)).fetchone()
    label = row[0] if row else f'jid:{sender_jid_row_id}'
    jid_cache[sender_jid_row_id] = label
    return label


def find_media_info(cur, message_id):
    candidates = []
    for table in ['message_media', 'media_refs', 'addon_message_media']:
        if has_table(cur, table):
            candidates.append((table, table_cols(cur, table)))
    for table, cols in candidates:
        fk_col = None
        for name in ['message_row_id', 'message_id', 'parent_message_row_id']:
            if name in cols:
                fk_col = name
                break
        if not fk_col:
            continue
        select_cols = [c for c in ['file_path', 'file_name', 'mime_type', 'media_name', 'media_caption', 'message_url'] if c in cols]
        if not select_cols:
            continue
        row = cur.execute(f"SELECT {', '.join(select_cols)} FROM {table} WHERE {fk_col}=? LIMIT 1", (message_id,)).fetchone()
        if row:
            data = dict(zip(select_cols, row))
            data['_table'] = table
            return data
    return {}


def resolve_source_file(media_root, media_info):
    file_path = media_info.get('file_path')
    file_name = media_info.get('file_name') or media_info.get('media_name')
    if file_path:
        cleaned = str(file_path).replace('\\', '/').lstrip('/')
        parts = cleaned.split('/')
        if 'Media' in parts:
            idx = parts.index('Media')
            rel_parts = parts[idx + 1:]
            candidate = media_root.joinpath(*rel_parts)
            if candidate.exists():
                return candidate
        candidate = media_root / Path(cleaned).name
        if candidate.exists():
            return candidate
    if file_name:
        matches = list(media_root.rglob(file_name))
        if matches:
            return matches[0]
    return None


def unique_target_path(target_dir, original_name, message_id):
    original = Path(original_name)
    stem = original.stem or 'file'
    ext = original.suffix
    candidate = target_dir / f'{stem}__msg{message_id}{ext}'
    counter = 1
    while candidate.exists():
        candidate = target_dir / f'{stem}__msg{message_id}_{counter}{ext}'
        counter += 1
    return candidate


def copy_media_file(src, dest_media_root, message_id):
    ext = src.suffix.lower()
    if ext in IMAGE_EXTS:
        sub = 'Images'
    elif ext in VIDEO_EXTS:
        sub = 'Video'
    elif ext in AUDIO_EXTS:
        sub = 'Audio'
    elif ext in DOC_EXTS:
        sub = 'Documents'
    else:
        sub = 'Other'
    target_dir = dest_media_root / sub
    target_dir.mkdir(parents=True, exist_ok=True)
    target = unique_target_path(target_dir, src.name, message_id)
    shutil.copy2(src, target)
    return target.relative_to(dest_media_root.parent).as_posix()


def fmt_ts(ts):
    if ts is None:
        return ''
    try:
        ts = int(ts)
        dt = datetime.fromtimestamp((ts / 1000) if ts > 10**12 else ts, tz=timezone.utc).astimezone()
        return dt.strftime('%d/%m/%Y %H:%M')
    except Exception:
        return str(ts)


def short_sender(label):
    if not label:
        return None
    return label.replace('@s.whatsapp.net', '').replace('@g.us', '')


def audio_mime_for(path_str):
    ext = Path(path_str).suffix.lower()
    return AUDIO_MIME_MAP.get(ext, 'audio/*')


def best_contact_name(contact_item):
    if not contact_item:
        return None
    for key in ['display_name', 'wa_name', 'sort_name', 'given_name', 'nickname']:
        value = contact_item.get(key)
        if value and str(value).strip():
            return str(value).strip()
    return None


def search_wa_contacts(wa_db_path, phone_digits):
    results = []
    if not wa_db_path:
        return results
    p = Path(wa_db_path)
    if not p.exists():
        return results
    con = sqlite3.connect(str(p))
    cur = con.cursor()
    tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()]
    if 'wa_contacts' not in tables:
        con.close()
        return results
    cols = [r[1] for r in cur.execute('PRAGMA table_info(wa_contacts)').fetchall()]
    wanted = [c for c in ['jid', 'number', 'display_name', 'wa_name', 'sort_name', 'given_name', 'nickname'] if c in cols]
    if 'jid' not in wanted:
        con.close()
        return results
    where_clauses = ['jid LIKE ?']
    params = [f'%{phone_digits}%']
    for c in ['number', 'display_name', 'wa_name', 'sort_name', 'given_name', 'nickname']:
        if c in cols:
            where_clauses.append(f'{c} LIKE ?')
            params.append(f'%{phone_digits}%')
    query = f"SELECT {', '.join(wanted)} FROM wa_contacts WHERE " + ' OR '.join(where_clauses)
    for row in cur.execute(query, params).fetchall():
        item = dict(zip(wanted, row))
        jid = item.get('jid')
        if jid and not is_group_jid(jid):
            results.append(item)
    con.close()
    private_first = sorted(results, key=lambda x: (0 if is_private_jid(x.get('jid', '')) else 1, x.get('jid', '')))
    return private_first


def resolve_via_wa_contacts(msg_cur, wa_db_path, phone_digits):
    candidates = search_wa_contacts(wa_db_path, phone_digits)
    for item in candidates:
        jid = item.get('jid')
        if not jid or is_group_jid(jid):
            continue
        row = msg_cur.execute('SELECT _id, raw_string FROM jid WHERE raw_string = ? LIMIT 1', (jid,)).fetchone()
        if row:
            chat_row_id, mode = resolve_chat_row_id(msg_cur, row[0])
            if chat_row_id:
                return row[0], row[1], chat_row_id, f'wa_contacts->{mode}', item
    return None, None, None, None, None


def page_filename(base_slug, page_num):
    return f'{base_slug}_page_{page_num:04d}.html'


def build_navigation(page_num, total_pages, base_slug):
    links = []
    if page_num > 1:
        links.append(f'<a href="{html.escape(page_filename(base_slug, 1))}">Prima</a>')
        links.append(f'<a href="{html.escape(page_filename(base_slug, page_num - 1))}">Precedente</a>')
    else:
        links.append('<span class="disabled">Prima</span>')
        links.append('<span class="disabled">Precedente</span>')
    links.append(f'<span class="current">Pagina {page_num} / {total_pages}</span>')
    if page_num < total_pages:
        links.append(f'<a href="{html.escape(page_filename(base_slug, page_num + 1))}">Successiva</a>')
        links.append(f'<a href="{html.escape(page_filename(base_slug, total_pages))}">Ultima</a>')
    else:
        links.append('<span class="disabled">Successiva</span>')
        links.append('<span class="disabled">Ultima</span>')
    return '<div class="pager">' + ''.join(f'<span>{x}</span>' for x in links) + '</div>'


def render_page(messages, title, out_html, is_group=False, note_extra=None, nav_html='', range_label=''):
    css = """
body{margin:0;font-family:'Segoe UI','Segoe UI Emoji','Apple Color Emoji','Noto Color Emoji',Arial,sans-serif;background:#0b141a;color:#e9edef}
.wrap{max-width:920px;margin:0 auto;min-height:100vh;background:#111b21}
.head{position:sticky;top:0;background:#202c33;padding:16px 20px;border-bottom:1px solid #2f3b43;z-index:2}
.head h1{margin:0;font-size:18px}
.sub{margin-top:6px;font-size:13px;color:#9fb0b8}
.chat{padding:18px;display:flex;flex-direction:column;gap:10px}
.msg{max-width:76%;padding:10px 12px;border-radius:10px;line-height:1.45;box-shadow:0 1px 0 rgba(0,0,0,.2)}
.me{align-self:flex-end;background:#005c4b}
.them{align-self:flex-start;background:#202c33}
.sender{font-size:12px;font-weight:700;color:#9fd3c7;margin-bottom:6px}
.meta{margin-top:6px;font-size:12px;color:#c7d1d5;opacity:.8;text-align:right}
.media img,.media video,.media audio{max-width:100%;border-radius:8px;margin-top:8px}
.text{white-space:pre-wrap;word-break:break-word}
.file{margin-top:8px;padding:8px 10px;background:rgba(255,255,255,.06);border-radius:8px}
a{color:#53bdeb}
.notice{font-size:13px;color:#9fb0b8;margin:10px 18px 0}
.pager{display:flex;flex-wrap:wrap;gap:10px;align-items:center;padding:12px 18px 0;color:#9fb0b8}
.pager a{display:inline-block;padding:6px 10px;background:#1f2c34;border-radius:8px;text-decoration:none}
.pager .disabled{display:inline-block;padding:6px 10px;background:#172127;border-radius:8px;opacity:.55}
.pager .current{display:inline-block;padding:6px 10px;background:#0f171c;border-radius:8px;color:#d8e1e5}
"""
    note = 'Esportazione locale da msgstore.db con media copiati in ./media'
    if is_group:
        note += ' • vista gruppo con mittente per ogni messaggio ricevuto'
    if note_extra:
        note += ' • ' + note_extra
    parts = [
        f'<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(title)}</title><style>{css}</style></head><body><div class="wrap"><div class="head"><h1>{html.escape(title)}</h1><div class="sub">{html.escape(range_label)}</div></div><div class="notice">{html.escape(note)}</div>{nav_html}<div class="chat">'
    ]
    for m in messages:
        parts.append('<div class="msg %s">' % ('me' if m['from_me'] else 'them'))
        if is_group and (not m['from_me']) and m.get('sender_label'):
            parts.append(f'<div class="sender">{html.escape(short_sender(m["sender_label"]))}</div>')
        if m['text']:
            parts.append(f'<div class="text">{html.escape(m["text"])}</div>')
        if m['media_rel']:
            p = html.escape(m['media_rel'])
            fn = html.escape(m['media_name'] or Path(m['media_rel']).name)
            ext = Path(m['media_rel']).suffix.lower()
            parts.append('<div class="media">')
            if ext in IMAGE_EXTS:
                parts.append(f'<a href="{p}" target="_blank" rel="noopener noreferrer"><img src="{p}" alt="{fn}"></a>')
            elif ext in VIDEO_EXTS:
                parts.append(f'<video controls preload="metadata"><source src="{p}"></video><div class="file"><a href="{p}" target="_blank" rel="noopener noreferrer">Apri video</a></div>')
            elif ext in AUDIO_EXTS:
                mime = html.escape(audio_mime_for(m['media_rel']))
                parts.append(f'<audio controls preload="metadata" src="{p}"><source src="{p}" type="{mime}">Il browser non supporta questo audio.</audio><div class="file"><a href="{p}" target="_blank" rel="noopener noreferrer">Apri audio</a></div>')
            else:
                parts.append(f'<div class="file"><a href="{p}" target="_blank" rel="noopener noreferrer">Apri file: {fn}</a></div>')
            parts.append('</div>')
        elif m['media_name']:
            parts.append(f'<div class="file">Allegato non trovato nella cartella Media: {html.escape(m["media_name"])}</div>')
        parts.append(f'<div class="meta">{html.escape(fmt_ts(m["timestamp"]))}</div></div>')
    parts.append(f'</div>{nav_html}</div></body></html>')
    out_html.write_text(''.join(parts), encoding='utf-8')


def render_paginated_html(messages, title, output_dir, base_slug, is_group=False, note_extra=None, page_size=200):
    if page_size <= 0:
        page_size = len(messages) or 1
    total_pages = max(1, math.ceil(len(messages) / page_size))
    generated = []
    for page_num in range(1, total_pages + 1):
        start = (page_num - 1) * page_size
        end = min(start + page_size, len(messages))
        chunk = messages[start:end]
        nav_html = build_navigation(page_num, total_pages, base_slug)
        range_label = f'Messaggi {start + 1}–{end} di {len(messages)}'
        out_html = output_dir / page_filename(base_slug, page_num)
        render_page(chunk, title, out_html, is_group=is_group, note_extra=note_extra, nav_html=nav_html, range_label=range_label)
        generated.append(out_html)
    return generated


def main():
    ap = argparse.ArgumentParser(description='Export WhatsApp single chats or groups from msgstore.db to local HTML with copied media')
    ap.add_argument('--db', required=True)
    ap.add_argument('--media-root', default=None)
    ap.add_argument('--wa-db', default='wa.db', help='Database contatti WhatsApp (wa.db) per fallback numeri->jid')
    ap.add_argument('--phone', default=None, help='Numero chat singola, es. 3932246510')
    ap.add_argument('--jid', default=None, help='JID completo, utile per gruppi: es. 123456789012345@g.us')
    ap.add_argument('--list-groups', action='store_true', help='Elenca i gruppi (chat_id, chat_jid, group_name) e salva gruppi_whatsapp.csv')
    ap.add_argument('--output-dir', default=None)
    ap.add_argument('--title', default=None)
    ap.add_argument('--emoji-map', default='legacy_emoji_map.json')
    ap.add_argument('--page-size', type=int, default=200, help='Numero di messaggi per pagina HTML')
    args = ap.parse_args()

    if args.list_groups:
        list_groups(args.db)
        return

    if not args.media_root or not args.output_dir:
        ap.error("--media-root e --output-dir sono obbligatori per l'esportazione")
    if not args.phone and not args.jid:
        raise RuntimeError('Devi specificare --phone oppure --jid')
    if args.phone and args.jid:
        raise RuntimeError('Usa solo uno tra --phone e --jid')

    db = Path(args.db)
    media_root = Path(args.media_root)
    output_dir = Path(args.output_dir)
    dest_media_root = output_dir / 'media'
    output_dir.mkdir(parents=True, exist_ok=True)
    dest_media_root.mkdir(parents=True, exist_ok=True)
    emoji_map = load_emoji_map(args.emoji_map)

    con = sqlite3.connect(str(db))
    cur = con.cursor()

    wa_contact_hit = None
    if args.jid:
        jid_id, raw_jid = find_jid_exact(cur, args.jid)
        chat_row_id, resolution_mode = resolve_chat_row_id(cur, jid_id)
        if not chat_row_id:
            raise RuntimeError(f'Nessuna chat trovata per JID {raw_jid}')
    else:
        phone_digits = re.sub(r'\D+', '', args.phone)
        if not phone_digits:
            raise RuntimeError('Numero telefono non valido')

        jid_id, raw_jid, chat_row_id, resolution_mode, wa_contact_hit = resolve_via_wa_contacts(cur, args.wa_db, phone_digits)
        if not chat_row_id:
            jid_id, raw_jid = find_jid_for_phone(cur, phone_digits)
            if is_group_jid(raw_jid):
                raise RuntimeError(f'Il numero {phone_digits} ha risolto un JID di gruppo ({raw_jid}). Usa --jid per i gruppi oppure verifica wa.db.')
            chat_row_id, resolution_mode = resolve_chat_row_id(cur, jid_id)
            if not chat_row_id:
                raise RuntimeError(f'Nessuna chat privata trovata per il numero {phone_digits} né tramite wa.db/wa_contacts, né direttamente, né tramite jid_map')

    is_group = raw_jid.endswith('@g.us')
    sender_col_exists = 'sender_jid_row_id' in table_cols(cur, 'message')
    group_subject = find_group_subject(cur, chat_row_id) if is_group else None
    header_title = args.title or group_subject or best_contact_name(wa_contact_hit) or raw_jid

    if sender_col_exists:
        rows = cur.execute('SELECT _id, from_me, timestamp, text_data, message_type, sender_jid_row_id FROM message WHERE chat_row_id = ? ORDER BY timestamp, _id', (chat_row_id,)).fetchall()
    else:
        rows = cur.execute('SELECT _id, from_me, timestamp, text_data, message_type FROM message WHERE chat_row_id = ? ORDER BY timestamp, _id', (chat_row_id,)).fetchall()

    messages = []
    copied = 0
    jid_cache = {}
    for row in rows:
        if sender_col_exists:
            mid, from_me, ts, text_data, message_type, sender_jid_row_id = row
        else:
            mid, from_me, ts, text_data, message_type = row
            sender_jid_row_id = None
        media_info = find_media_info(cur, mid)
        src = resolve_source_file(media_root, media_info) if media_info else None
        media_rel = copy_media_file(src, dest_media_root, mid) if src else None
        if media_rel:
            copied += 1
        media_name = media_info.get('file_name') or media_info.get('media_name') or (src.name if src else '')
        text_norm = normalize_legacy_emoji(text_data or '', emoji_map)
        sender_label = get_sender_label(cur, sender_jid_row_id, jid_cache) if is_group else None
        messages.append({
            'id': mid,
            'from_me': bool(from_me),
            'timestamp': ts,
            'text': text_norm,
            'message_type': message_type,
            'media_name': media_name,
            'media_rel': media_rel,
            'raw_jid': raw_jid,
            'sender_label': sender_label,
        })

    base_slug = re.sub(r'[^a-zA-Z0-9._-]+', '_', raw_jid)
    note_extra = None
    if wa_contact_hit:
        pieces = [wa_contact_hit.get(k) for k in ['display_name', 'wa_name', 'sort_name', 'given_name', 'nickname', 'jid'] if wa_contact_hit.get(k)]
        if pieces:
            note_extra = 'risolto via wa.db: ' + ' | '.join(dict.fromkeys(pieces))
    generated_pages = render_paginated_html(messages, header_title, output_dir, base_slug, is_group=is_group, note_extra=note_extra, page_size=args.page_size)

    print(f'Chat JID: {raw_jid}')
    print(f'chat_row_id: {chat_row_id}')
    print(f'Resolution mode: {resolution_mode}')
    print(f'Is group: {is_group}')
    print(f'Header title: {header_title}')
    if group_subject:
        print(f'Group subject: {group_subject}')
    if wa_contact_hit:
        print(f'wa.db contact match: {wa_contact_hit}')
    print(f'Messages exported: {len(messages)}')
    print(f'Media copied: {copied}')
    print(f'HTML pages generated: {len(generated_pages)}')
    print(f'First page: {generated_pages[0] if generated_pages else "N/A"}')
    print(f'Legacy emoji mapping entries loaded: {len(emoji_map)}')

if __name__ == '__main__':
    main()

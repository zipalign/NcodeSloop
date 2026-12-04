---
layout: post
title: "Creare una pagina web navigabile con le chat di WhatsApp"
date: 2026-12-04 12:00:00 +0100
lang: it
ref: wa-export
description: "Creare una pagina web navigabile con le chat di WhatsApp"
article: true
categories:
  - howto
  - whatsapp
---

Nel lento ma progressivo percorso di disconnessione ed emancipazione dalle big tech, ho trovato e messo a punto un sistema adatto al mio specifico caso per esportare le chat coi miei contatti WhatsApp.

Lì dentro ci sono 15 anni di vita, e sono sempre stati estremamente a rischio durante tutti i cambi di firmware e telefono che abbia mai effettuato nel corso del tempo. Sono però riuscito a preservare tutto, almeno per un 90%, e adesso voglio archiviare le chat più importanti in maniera da non dover essere sempre vincolato all'utilizzo di quella piattaforma di messaggistica per andare a ricercare le vecchie conversazioni.

Il requisito fondamentale per poter proseguire è avere ottenuto i permessi di root sul proprio telefono. Senza di quelli, l'esportazione prevedrebbe un passaggio ulteriore di decodifica archivio. Io ci ho provato, ma personalmente non ci sono riuscito. Molto probabilmente ho sbagliato qualcosa nello script di decrittazione, ma piuttosto che perdere tempo nel debug ho preferito scegliere la via comoda, dal momento che dal giorno stesso in cui ho comprato il mio telefono ho sbloccato il bootloader e ottenuto i privilegi di root con Magisk.

Bisogna quindi tirare fuori dal telefono questi 2 file:

- <span class="inline-path">msgstore.db</span>
- <span class="inline-path">wa.db</span>

Entrambi archiviati sotto <span class="inline-path">/data/data/com.whatsapp/databases</span> [directory navigabile solo coi permessi di root].

Una volta estratti i file dal loro percorso di salvataggio, vanno copiati su una directory del PC.

Uso ancora una macchina con Windows 10, sto ovviamente valutando il passaggio a una distro GNU/Linux per riottenere quelle vibes a me tanto care nel lontano 2008, ma è ancora un progetto work in progress.

I due file di cui sopra vanno messi nella root di una directory creata ad hoc [meglio se a un percorso breve, tipo <span class="inline-path">X:\WA-Export</span>].

Sempre all'interno di quella directory poi, va copiata la directory <span class="inline-path">/Media</span> presente al percorso <span class="inline-path">Android/media/com.whatsapp/WhatsApp</span>. Questa directory è navigabile sul telefono anche senza permessi di root, ma dal momento che sia per dimensione che per numero di file e sottodirectory allocate è una cartella piuttosto ostica da copiare fuori dal telefono con un banale cavo USB tramite protocollo MTP, io ho trovato un metodo alternativo.

Usando [Autosync di ttxapps](https://play.google.com/store/apps/details?id=com.ttxapps.autosync){:target="_blank"}, ho configurato una directory sul mio account pCloud per sincronizzarsi automaticamente con quel percorso. In questo modo i file e la struttura originale di archiviazione vengono mantenuti intatti e in più ho una copia di backup su cloud.

Dal momento che quella stessa directory su pCloud la posso sincronizzare anche sul PC, è molto più rapido e comodo avere già una copia pronta sul computer da poter copincollare nella directory di esportazione, tipo <span class="inline-path">X:\WA-Export</span>.

Ricapitolando quindi, avrò una directory chiamata <span class="inline-path">WA-Export</span> con al suo interno la directory <span class="inline-path">\Media</span> di WhatsApp, esportata dal telefono, e i due file <span class="inline-path">.db</span> esportati dalla directory accessibile solo coi permessi di root.

Ora dovrò copiare al suo interno altri 2 file:

- [Questo script in Python]({{ '/assets/files/WA-export/wa_single_chat_exporter.py' | relative_url }}){:target="_blank"} [bisogna ovviamente avere [Python](https://www.python.org/downloads/){:target="_blank"} installato sulla propria macchina e aggiungerlo al [PATH]({{ '/assets/files/WA-export/PATH-python.png' | relative_url }}){:target="_blank"} nelle variabili d'ambiente]
- Il [file <span class="inline-path">.json</span>]({{ '/assets/files/WA-export/legacy_emoji_map.json' | relative_url }}){:target="_blank"} con la mappa delle emoji

Ora c'è tutto per iniziare l'esportazione.

Il comando da dare via cmd o PowerShell è il seguente:

```bash
py wa_single_chat_exporter.py --db msgstore.db --wa-db wa.db --media-root Media --phone 3333333333 --output-dir output\chat-3333333333 --title "Nome Contatto" --page-size 200
```

Va sostituito ovviamente il numero di telefono del contatto [senza prefisso internazionale] e si può personalizzare il nome del contatto che apparirà nella directory creata ad hoc.

Ho aggiunto allo script il suffisso <span class="inline-path">--page-size 200</span> al fine di non appesantire la pagina HTML creata, utile soprattutto per conversazioni ricche di contenuti.

Per quanto riguarda invece i gruppi, il procedimento è piuttosto simile, ma bisogna ottenere la lista dei relativi <span class="inline-path">chat_id</span>, <span class="inline-path">chat_jid</span> e <span class="inline-path">group_name</span>.

Per farlo, sempre tramite cmd o PowerShell, bisogna prima scaricare [SQLite](https://sqlite.org/download.html){:target="_blank"} [per me il file <span class="inline-path">.zip</span> di <span class="inline-path">sqlite-tools-win-x64</span>] e posizionare i file contenuti nello <span class="inline-path">.zip</span> sotto <span class="inline-path">C:</span> nella directory <span class="inline-path">\sqlite</span>.

Fatto ciò, si deve aggiungere anche quella cartella al PATH delle [variabili d'ambiente]({{ '/assets/files/WA-export/PATH-sqlite.png' | relative_url }}){:target="_blank"} del sistema, e poi dare da cmd o PowerShell il comando:

```sql
sqlite3 -header -csv msgstore.db "
SELECT
c._id AS chat_id,
j.raw_string AS chat_jid,
c.subject AS group_name
FROM chat c
JOIN jid j
ON c.jid_row_id = j._id
WHERE j.raw_string LIKE '%@g.us'
ORDER BY c._id ASC;
" > gruppi_whatsapp.csv
```

Si otterrà così un file CSV con tutti i gruppi presenti nel database di WhatsApp, da usare come matrice per l'esportazione delle chat e relativi allegati.

Per farlo, si usa sempre Python con questo comando:

```bash
py wa_single_chat_exporter.py --db msgstore.db --media-root Media --jid 333333333333-1234567890@g.us --output-dir output\gruppo-1234567890 --title "Nome Gruppo"
```

Va ovviamente sostituito il JID con quello ricavato all'interno del file <span class="inline-path">.csv</span> ottenuto con SQLite, e si può personalizzare il nome della directory di output sostituendo <span class="inline-path">Nome Gruppo</span>.

In questo modo avremo offline, in formato HTML navigabile e con lo stile di una chat a bolle, comprensiva di allegati audio, video e immagini, ogni conversazione importante che era archiviata sull'app di WhatsApp.

[Qui]({{ '/assets/files/WA-export/chat/example.html' | relative_url }}){:target="_blank"} un esempio.
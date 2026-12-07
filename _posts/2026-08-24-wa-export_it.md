---
layout: post
title: "creare una pagina web navigabile con le chat di whatsapp"
date: 2026-08-24 12:00:00 +0100
lang: it
ref: wa-export
description: "creare una pagina web navigabile con le chat di whatsapp"
article: true
categories:
  - howto
  - whatsapp
---

nel lento ma progressivo percorso di disconnessione ed emancipazione dalle big tech, ho trovato e messo a punto un sistema adatto al mio specifico caso per esportare le chat coi miei contatti whatsapp.
lì dentro ci sono 15 anni di vita, e sono sempre stati estremamente a rischio durante tutti i cambi di firmware e telefono che abbia mai effettuato nel corso del tempo. sono però riuscito a preservare tutto, almeno per un 90%, e adesso voglio archiviare le chat più importanti in maniera da non dover essere sempre vincolato all'utilizzo di quella piattaforma di messaggistica per andare a ricercare le vecchie conversazioni.
il requisito fondamentale per poter proseguire è avere ottenuto i permessi di root sul proprio telefono. senza di quelli, l'esportazione prevedrebbe un passaggio ulteriore di decodifica archivio. io ci ho provato, ma personalmente non ci sono riuscito. molto probabilmente ho sbagliato qualcosa nello script di decrittazione, ma piuttosto che perdere tempo nel debug ho preferito scegliere la via comoda, dal momento che dal giorno stesso in cui ho comprato il mio telefono ho sbloccato il bootloader e ottenuto i privilegi di root con magisk.
bisogna quindi tirare fuori dal telefono questi 2 file:

- <span class="inline-path">msgstore.db</span>
- <span class="inline-path">wa.db</span>

entrambi archiviati sotto <span class="inline-path">/data/data/com.whatsapp/databases</span> [directory navigabile solo coi permessi di root].
una volta estratti i file dal loro percorso di salvataggio, vanno copiati su una directory del pc.
uso ancora una macchina con windows 10, sto ovviamente valutando il passaggio a una distro gnu/linux per riottenere quelle vibes a me tanto care nel lontano 2008, ma è ancora un progetto work in progress.
i due file di cui sopra vanno messi nella root di una directory creata ad hoc [meglio se a un percorso breve, tipo <span class="inline-path">X:\WA-Export</span>].
sempre all'interno di quella directory poi, va copiata la directory <span class="inline-path">/Media</span> presente al percorso <span class="inline-path">Android/media/com.whatsapp/WhatsApp</span>. questa directory è navigabile sul telefono anche senza permessi di root, ma dal momento che sia per dimensione che per numero di file e sottodirectory allocate è una cartella piuttosto ostica da copiare fuori dal telefono con un banale cavo USB tramite protocollo MTP, io ho trovato un metodo alternativo:
usando [autosync di ttxapps](https://metactrl.com/){:target="_blank"}, ho configurato una directory sul mio account pCloud per sincronizzarsi automaticamente con quel percorso. in questo modo i file e la struttura originale di archiviazione vengono mantenuti intatti e in più ho una copia di backup su cloud.
dal momento che quella stessa directory su pCloud la posso sincronizzare anche sul pc, è molto più rapido e comodo avere già una copia pronta sul computer da poter copincollare nella directory di esportazione, tipo <span class="inline-path">X:\WA-Export</span>.

ricapitolando quindi, avrò una directory chiamata <span class="inline-path">WA-Export</span> con al suo interno la directory <span class="inline-path">\Media</span> di whatsapp, esportata dal telefono, e i due file <span class="inline-path">.db</span> esportati dalla directory accessibile solo coi permessi di root.
ora dovrò copiare al suo interno altri 2 file:

- [questo script in python]({{ '/assets/files/WA-export/wa_single_chat_exporter.py' | relative_url }}){:target="_blank"} [bisogna ovviamente avere [python](https://www.python.org/downloads/){:target="_blank"} installato sulla propria macchina e aggiungerlo al [path](#){: .text-popup-link data-popup-text="per aggiungere python alle variabili d'ambiente in windows, vai su pannello di controllo > sistema > impostazioni di sistema avanzate > variabili d'ambiente, quindi modifica la variabile PATH aggiungendo il percorso di installazione di python, ad esempio C:\Python3x. assicurati di riavviare il prompt dei comandi per applicare le modifiche" } nelle variabili d'ambiente]
- il [file <span class="inline-path">.json</span>]({{ '/assets/files/WA-export/legacy_emoji_map.json' | relative_url }}){:target="_blank"} con la mappa delle emoji

ora c'è tutto per iniziare l'esportazione.
il comando da dare via cmd o powershell è il seguente:

```bash
py wa_single_chat_exporter.py --db msgstore.db --wa-db wa.db --media-root Media --phone 3333333333 --output-dir output\chat-3333333333 --title "Nome Contatto" --page-size 200
```

va sostituito ovviamente il numero di telefono del contatto [senza prefisso internazionale] e si può personalizzare il nome del contatto che apparirà nella directory creata ad hoc.
ho aggiunto allo script il suffisso <span class="inline-path">--page-size 200</span> al fine di non appesantire la pagina html creata, utile soprattutto per conversazioni ricche di contenuti.
per quanto riguarda invece i gruppi, il procedimento è piuttosto simile, ma bisogna ottenere la lista dei relativi <span class="inline-path">chat_id</span>, <span class="inline-path">chat_jid</span> e <span class="inline-path">group_name</span>.
per farlo, sempre tramite cmd o powershell, bisogna prima scaricare [sqlite](https://sqlite.org/download.html){:target="_blank"} [per me il file <span class="inline-path">.zip</span> di <span class="inline-path">sqlite-tools-win-x64</span>] e posizionare i file contenuti nello <span class="inline-path">.zip</span> sotto <span class="inline-path">C:</span> nella directory <span class="inline-path">\sqlite</span>.
fatto ciò, si deve aggiungere anche quella cartella al path delle [variabili d'ambiente](#){: .text-popup-link data-popup-text="per aggiungere SQLite alle variabili d'ambiente in windows, vai su pannello di controllo > sistema > impostazioni di sistema avanzate > variabili d'ambiente, quindi modifica la variabile PATH aggiungendo il percorso di installazione di SQLite, ad esempio C:\sqlite. assicurati di riavviare il prompt dei comandi per applicare le modifiche" } del sistema, e poi dare da cmd o powershell il comando:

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

si otterrà così un file .csv con tutti i gruppi presenti nel database di whatsapp, da usare come matrice per l'esportazione delle chat e relativi allegati.
per farlo, si usa sempre python con questo comando:

```bash
py wa_single_chat_exporter.py --db msgstore.db --media-root Media --jid 333333333333-1234567890@g.us --output-dir output\gruppo-1234567890 --title "Nome Gruppo"
```

va ovviamente sostituito il jid con quello ricavato all'interno del file <span class="inline-path">.csv</span> ottenuto con sqlite, e si può personalizzare il nome della directory di output sostituendo <span class="inline-path">Nome Gruppo</span>.
in questo modo avremo offline, in formato html navigabile e con lo stile di una chat a bolle, comprensiva di allegati audio, video e immagini, ogni conversazione importante che era archiviata sull'app di whatsapp.
[qui]({{ '/assets/files/WA-export/chat/example.html' | relative_url }}){:target="_blank"} un esempio.
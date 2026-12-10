---
layout: post
title: "trasformare le chat di whatsapp in una pagina web navigabile"
date: 2026-08-24
lang: it
ref: wa-export
description: "trasformare le chat di whatsapp in una pagina web navigabile"
article: true
categories: [howto, android, whatsapp]
---

## emancipazione da meta e salvaguardia dei ricordi

nel lento ma progressivo percorso di disconnessione ed emancipazione dalle big tech, ho trovato e messo a punto un sistema adatto al mio specifico caso per esportare le chat con i miei contatti whatsapp.
lì dentro ci sono 15 anni di vita, e sono sempre stati estremamente a rischio durante tutti i cambi di firmware e telefono che abbia mai effettuato nel corso del tempo. sono però riuscito a preservare tutto, almeno per un buon 90%, e adesso voglio archiviare le chat più importanti in maniera da non dover essere sempre vincolato all'utilizzo di quella piattaforma di messaggistica per andare a ricercare le vecchie conversazioni.

**work in progress:** la procedura descritta in questo articolo è ancora in fase di sviluppo e non è completa al 100%. funziona nel mio caso specifico, ma potrebbe non coprire ogni situazione, versione di whatsapp o configurazione del telefono, e alcuni passaggi potrebbero cambiare o essere integrati in futuro. l'articolo verrà aggiornato man mano che il metodo viene perfezionato.

## procedure preliminari

il requisito fondamentale per poter proseguire è avere ottenuto i permessi di root sul proprio telefono. senza di quelli, l'esportazione prevedrebbe un passaggio ulteriore di decodifica archivio. io ci ho provato, ma personalmente non ci sono riuscito. molto probabilmente ho sbagliato qualcosa nello script di decrittazione, ma piuttosto che perdere tempo nel debug ho preferito scegliere la via comoda, dal momento che dal giorno stesso in cui ho comprato il mio telefono ho sbloccato il bootloader e ottenuto i privilegi di root con magisk.

bisogna quindi tirare fuori dal telefono questi 2 file:

- <span class="inline-path">msgstore.db</span> [i messaggi]
- <span class="inline-path">wa.db</span> [la rubrica, da cui lo script ricava i nomi dei contatti]

entrambi archiviati sotto <span class="inline-path">/data/data/com.whatsapp/databases</span> [directory navigabile solo coi permessi di root].

**attenzione alla privacy:** questi due file, e le pagine html che da essi si ottengono, contengono conversazioni private. conviene tenerli su un disco cifrato o comunque in una directory che non venga sincronizzata o pubblicata da nessuna parte.

## preparare la directory sul pc

una volta estratti i file dal loro percorso di salvataggio, vanno copiati su una directory del PC.
uso ancora una macchina con windows 10, sto ovviamente valutando il passaggio a una distro GNU/Linux per riottenere quelle vibes a me tanto care nel lontano 2008, ma è ancora un progetto work in progress.
i due file di cui sopra vanno messi nella root di una directory creata ad hoc [meglio se a un percorso breve, tipo <span class="inline-path">X:\WA-Export</span>].
sempre all'interno di quella directory poi, va copiata la directory <span class="inline-path">/Media</span> presente al percorso <span class="inline-path">Android/media/com.whatsapp/WhatsApp</span> [da android 11 in poi la directory è quella riportata. sui telefoni più vecchi, o con installazioni vecchie, si trova invece in <span class="inline-path">WhatsApp/Media</span> nella root della memoria interna].

### copiare la directory /Media

questa directory è navigabile sul telefono anche senza permessi di root, ma dal momento che sia per dimensione che per numero di file e sottodirectory allocate è piuttosto ostica da copiare fuori dal telefono con un banale cavo USB tramite protocollo MTP, io ho trovato un metodo alternativo:
usando [autosync](https://metactrl.com/){:target="_blank"} di metaCTRL, ho configurato una directory su un mio cloud privato per sincronizzarsi automaticamente con quel percorso. in questo modo i file e la struttura originale di archiviazione vengono mantenuti intatti e in più ho una copia di backup su cloud.
visto che quella stessa directory su cloud la posso sincronizzare anche sul pc, è molto più rapido e comodo avere già una copia pronta sul computer da poter copincollare nella directory di esportazione, tipo <span class="inline-path">X:\WA-Export</span>.

### i file dello script

ricapitolando quindi, avrò una directory chiamata <span class="inline-path">WA-Export</span> con al suo interno la directory <span class="inline-path">\Media</span> di whatsapp, esportata dal telefono, e i due file <span class="inline-path">.db</span> esportati dalla directory accessibile solo coi permessi di root.
ora dovrò copiare al suo interno altri due file:

- [questo script in python]({{ '/assets/files/WA-export/wa_chat_exporter.py' | relative_url }}){:target="_blank"} [bisogna ovviamente avere [python](https://www.python.org/downloads/){:target="_blank"} installato sulla propria macchina e aggiungerlo al [path](#){: .text-popup-link data-popup-text="per aggiungere python alle variabili d'ambiente in windows, vai su pannello di controllo > sistema > impostazioni di sistema avanzate > variabili d'ambiente, quindi modifica la variabile PATH aggiungendo il percorso di installazione di python, ad esempio C:\Python3x. assicurati di riavviare il prompt dei comandi per applicare le modifiche" } nelle variabili d'ambiente]
- il [file <span class="inline-path">.json</span>]({{ '/assets/files/WA-export/legacy_emoji_map.json' | relative_url }}){:target="_blank"} con la mappa delle emoji

## esportare la chat di un contatto

ora c'è tutto per iniziare l'esportazione.
il comando da dare via cmd o powershell è il seguente [i valori sono d'esempio]:

```bash
py wa_chat_exporter.py --db msgstore.db --wa-db wa.db --media-root Media --phone 3331234567 --output-dir output\chat-3331234567 --title "Nome Contatto" --page-size 200
```

va sostituito ovviamente il numero di telefono d'esempio con quello del contatto [senza prefisso internazionale]. con <span class="inline-path">--title</span> si può personalizzare il nome del contatto che apparirà in cima alle pagine html generate [se lo si omette, lo script usa il nome presente in rubrica].
ho aggiunto allo script il suffisso <span class="inline-path">--page-size 200</span> al fine di non appesantire la pagina html creata, utile soprattutto per conversazioni ricche di contenuti: la chat viene spezzata in più pagine da 200 messaggi ciascuna, con i link per scorrere tra l'una e l'altra.

## esportare un gruppo

per quanto riguarda invece i gruppi, il procedimento è piuttosto simile, ma al posto del numero di telefono serve il <span class="inline-path">jid</span> del gruppo, che ha sempre la forma <span class="inline-path">...@g.us</span>.
per ottenerlo basta chiedere allo script di elencare tutti i gruppi presenti nel database:

```bash
py wa_chat_exporter.py --db msgstore.db --list-groups
```

verrà stampata la lista con <span class="inline-path">chat_id</span>, <span class="inline-path">chat_jid</span> e <span class="inline-path">group_name</span>, e salvata anche in un file <span class="inline-path">whatsapp_groups.csv</span> nella stessa directory, apribile con excel. il valore della colonna <span class="inline-path">chat_jid</span> è quello da usare nel comando di esportazione:

```bash
py wa_chat_exporter.py --db msgstore.db --media-root Media --jid 3331234567-1234567890@g.us --output-dir output\group-1234567890 --title "Nome Gruppo" --page-size 200
```

va ovviamente sostituito il jid d'esempio con quello del gruppo che si vuole esportare, e si può personalizzare il nome che apparirà in cima alle pagine sostituendo <span class="inline-path">Nome Gruppo</span>. nelle chat di gruppo, per ogni messaggio ricevuto viene mostrato anche il mittente.

## il risultato

in questo modo avremo offline, in formato html navigabile e con lo stile di una chat a bolle, comprensiva di allegati audio, video e immagini, ogni conversazione importante che era archiviata sull'app di whatsapp.
[qui]({{ '/assets/files/WA-export/chat/example_it.html' | relative_url }}){:target="_blank"} una pagina d'esempio di come apparirà una chat dopo l'esportazione [non si tratta di un frammento di chat reale, dal momento che la diffusione non consensuale di tali dati configurerebbe un reato penale].

ricordo che questa procedura è ancora un *work in progress*: alcuni elementi delle chat potrebbero non essere gestiti perfettamente, e lo script è in continua evoluzione. se qualcosa non funziona come previsto in un determinato caso specifico, il risultato potrebbe differire da quello mostrato nell'esempio.
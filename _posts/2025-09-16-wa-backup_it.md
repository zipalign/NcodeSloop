---
layout: post
title: "creare un backup whatsapp su cloud senza un account google"
date: 2025-09-16
lang: it
ref: wa-backup
description: "creare un backup whatsapp su cloud senza un account google"
article: true
categories: [howto, android, whatsapp]
---

## le profonde radici dell'archivio chat di whatsapp

era il 2010 quando acquistai il mio primo telefono android. costava 199€ e lo acquistai grazie al rimborso aziendale del quale il mio primo contratto serio di lavoro mi consentiva di poter beneficiare.

era un [sony ericsson X8](https://www.gsmarena.com/sony_ericsson_xperia_x8-3403.php){:target="_blank"}. un telefono che oggi ha 15 anni, ma a guardarlo adesso sembra ne abbia almeno il doppio, tanto si è sviluppata la tecnologia dal 2010.

grazie alle potenzialità che offriva un sistema operativo così future-proof come android, riuscii a lasciarmi alle spalle gli sms e la frustrazione di poter inviare foto solo tramite costosissimi mms, perché potevo finalmente usare anche io quel prodigio tecnologico chiamato whatsapp. era una piccola rivoluzione: immagini, vocali, video, parole, tutto incluso nel traffico internet che già pagavo al mio provider.

nei primi passaggi da un firmware all'altro sul mio telefono [perché sono sempre stato eccessivamente nerd, e ho sempre trovato troppo strette le limitazioni che rispondono al nome di *default*] fui costretto a perdere i primi archivi di messaggi e chat whatsapp.
ma una volta imparata la lezione, sono riuscito più o meno a tenere un archivio abbastanza lineare delle mie chat, almeno a partire dal 2012.

questo archivio è sopravvissuto a una dozzina di cambi di telefono e a un numero di almeno tre cifre di firmware cambiati [per un periodo anche con cadenza settimanale, ai bei tempi degli orange fridays di Xiaomi].
ad oggi, dopo 13 anni, [questo archivio]({{ '/assets/files/wa-backup/wa-size.jpg' | relative_url }}){: .image-popup } consta di circa 18GB.

## quando il backup ha iniziato a costare

qualche anno fa finalmente whatsapp ha implementato una funzione piuttosto pratica: sincronizzare i backup delle chat con un account google, in modo da avere una copia in cloud sullo spazio gdrive che fosse sempre aggiornata. in questo modo, qualsiasi cosa potesse accadere al telefono [furto, autocombustione, frittura della scheda madre, kernel-panic] le chat non sarebbero state salvate solo in locale, ma anche al sicuro sul cloud di big G.
ottimo, un layer di sicurezza che potesse far sì di non vedere perdute, oltre al telefono, anche le chat archiviate dentro whatsapp.

un paio di anni fa però Google fece una scelta commerciale del tutto proficua [per lei]: comunicò che lo spazio occupato dai backup di whatsapp sarebbe stato conteggiato nel cumulo di spazio disponibile su gdrive.
gli account google con un piano gratuito godono di uno spazio massimo di 15GB totali [comprese email, foto, file, ecc.].

ça va sans dire che per me avrebbe significato la perdita di quel layer di sicurezza di cui sopra. non avrei più potuto salvare i miei backup su gdrive e sarei stato costretto a tenerlo solo in locale, con tutti i rischi connessi.

decisi quindi di procrastinare, e per qualche mese rinnovavo ogni 30 giorni il mio abbonamento google one, che costava 2€/mo e mi dava 100GB di spazio su gdrive. più che sufficienti per farci stare dentro tutto: email, foto, tutto il resto e anche il backup delle chat whatsapp.
poi un anno fa decisi di procrastinare ancora di più, e sottoscrissi un abbonamento annuale di 20€/y a google one.

il prossimo fine settimana però questo abbonamento sarebbe scaduto, e avrei dovuto rinnovarlo. per un altro anno, o almeno per un altro mese.

## l'emancipazione da google

ma già da qualche tempo avevo preso le giuste precauzioni. grazie a [una meravigliosa app](https://metactrl.com/#our-apps){:target="_blank"} [must-have del quale non posso più fare a meno, forse l'app più importante che abbia mai installato sui miei dispositivi mobili], ho già sincronizzato il mio backup locale di whatsapp con un servizio di cloud hosting a mia scelta.

e quindi stamattina ho fatto un ulteriore passo in avanti rispetto alla mia emancipazione da google e dalla morsa del pagamento delle subscription: ho disattivato la mia subscription a google one.
in questo modo posso conservare al sicuro i miei ultimi 13 anni di messaggi whatsapp ed evitare di pagare a google un abbonamento che, obiettivamente, mi seccava tremendamente dover continuare a sobbarcarmi.

senza contare che sto piano piano cercando di emanciparmi dai servizi google.
mi rendo ben conto che si tratta di una missione quasi impossibile, dal momento che la stragrande maggioranza dei servizi che uso quotidianamente per praticamente ogni cosa è fornito da big G o da un'azienda made in USA come meta o microsoft, ma se non altro voglio provare a smussare questa dipendenza per quanto possibile.

ho sempre bollato come eccessivamente paranoici quelli che si facevano portavoce dei diritti sulla privacy online e sull'uso consapevole degli strumenti tecnologici. per poter usufruire gratuitamente di servizi di qualità, è implicito che il prezzo da pagare sia la compravendita di dati e la profilazione. ma credo che siamo arrivati a un punto della storia in cui questo tipo di argomenti vada analizzato secondo una prospettiva nuova ed aggiornata, e [ciò che ci aspetta](https://fightchatcontrol.eu/){:target="_blank"} in un futuro spero il meno prossimo possibile, non è comunque rassicurante per niente.

## sincronizzare il backup su un cloud a scelta

ma vediamo nel dettaglio come sincronizzare il backup di whatsapp con un servizio di cloud hosting a nostra scelta.

l'app autosync di metaCTRL, a differenza di altre app come swift backup, consente di accedere alla directory /Android presente nell'archiviazione utente /sdcard, e questo è un passaggio fondamentale.
i backup di whatsapp [compresi anche tutto il resto dei file come immagini, documenti, note vocali, sticker, ecc..] vengono salvati lì dentro, ed è necessario potervi accedere per trasferire il tutto su cloud.

questo è l'elenco dei servizi cloud supportati nativamente da autosync:

- Google Drive
- OneDrive
- Dropbox
- Box
- MEGA
- pCloud
- Yandex.Disk
- Nextcloud
- ownCloud
- WebDAV
- LAN/SMB
- SFTP
- FTP

soprattutto gli ultimi protocolli consentono di impostare la sincronizzazione in maniera svincolata dai grandi player che invece sono all'inizio dell'elenco.

una volta impostate le credenziali d'accesso al servizio scelto, dobbiamo riprodurre sul cloud la stessa gerarchia di directory/file presenti sul telefono. quindi creiamo sul cloud una directory chiamata `whatsapp_backup` e impostiamola in maniera tale che contenga al suo interno tutto ciò che è salvato dentro `/sdcard/Android/media/com.whatsapp`
in questo modo avremo sul cloud il percorso `/whatsapp_backup/WhatsApp` che contiene i nostri file.

ricordiamoci di impostare la sincronizzazione tramite autosync in maniera che sia *upload mirror* [così che vengano sincronizzate anche le cancellazioni] e soprattutto non mettiamo la spunta sull'esclusione dei file nascosti o delle sottocartelle.

## ripristinare il backup su un nuovo telefono

quando dovremo ripristinare il backup di whatsapp su un nuovo telefono o su una installazione pulita del SO, dovremo procedere in questo modo:
innanzitutto dobbiamo ricreare a mano sul telefono la stessa struttura sotto la cartella `/Android`, facendo bene attenzione ad avere questo percorso: `/Android/media/com.whatsapp/WhatsApp`. al suo interno poi ci saranno le varie cartelle `Backups`, `Databases`, `Media`, ecc..

per riportare a quel percorso i file che abbiamo salvato sul cloud, possiamo riconfigurare autosync in modo che lo faccia in automatico, ma ***prima*** dobbiamo creare a mano la struttura delle directory sul telefono. solo dopo impostare autosync per il download [e non più *upload mirror*] dal cloud al telefono.
potremmo anche riportare i file tramite MTP, collegando il telefono a un computer che abbia già in locale i file sincronizzati in precedenza, ma il protocollo MTP è estremamente lento e farraginoso, soprattutto con una mole importante di file da gestire.

fino a questo momento però, per il ripristino del backup, non abbiamo ancora mai reinstallato whatsapp sul telefono.
e questo è un passaggio fondamentale: l'installazione di whatsapp sul telefono va effettuata solo dopo che la struttura sotto `/Android/media/` è stata creata e riempita di tutti i file e cartelle, altrimenti il ripristino non viene proposto in fase di avvio.

una volta terminata la copia / download di tutti i file, possiamo installare whatsapp e fare il primo avvio. inseriamo il numero di telefono collegato al backup fatto in precedenza e subito dopo ci verrà [proposto il ripristino]({{ '/assets/files/wa-backup/wa-restore.png' | relative_url }}){: .image-popup }.

attenzione però: se sul telefono è configurato un account google con un backup su gdrive, whatsapp potrebbe proporci quello al posto del backup locale. per forzare il ripristino dal backup locale, prima di avviare whatsapp possiamo rimuovere temporaneamente l'account google dal telefono [impostazioni > account], e riaggiungerlo a ripristino completato.

è importante ripristinare in questa fase. se cliccassimo su "skip", il backup non verrebbe ripristinato e al backup successivo quello esistente verrebbe sostituito da uno che contiene solo le chat ricevute da quel momento in poi.
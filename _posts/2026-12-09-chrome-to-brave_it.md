---
layout: post
title: "da google chrome a brave: costi e benefici"
date: 2026-12-09
lang: it
ref: chrome-to-brave
description: "da google chrome a brave: costi e benefici"
article: true
categories: [browser, privacy]
---

## google chrome über alles

google chrome è senza dubbio ~~il nuovo internet explorer~~ il browser web più utilizzato al mondo [intorno al 70%, secondo le [ultime stime]({{ '/assets/files/chrome-brave/browser_rank.pdf' | relative_url }}){:target="_blank" rel="noopener"}] mentre brave si attesta sotto al punto percentuale. entrambi sono basati su chromium e usano quindi lo stesso motore di rendering [blink, nato nel 2013 da un fork di webcore, il cuore di webkit] e lo stesso motore javascript [v8]. in buona sostanza il vantaggio di uno sull'altro non sta nella compatibilità con i siti né in una differenza sostanziale di prestazioni, ma piuttosto negli strumenti a disposizione: da una parte la tutela della privacy, dall'altra l'ecosistema e l'interconnessione con i servizi google [a patto di prestare il fianco a tracciamento e profilazione]. ma nel dettaglio, cosa cambia nella vita di tutti i giorni se si passa dall'uno all'altro, e cosa si perde nel farlo?

## cosa si guadagna

la differenza principale sono le impostazioni predefinite. brave blocca annunci e tracker senza che si debba installare nulla, grazie a shields [una funzione integrata nel browser, non un'estensione]. chrome, invece, lascia questo compito alle estensioni.
e qui c'è il punto che pesa di più. google sta portando avanti manifest v3, il nuovo modello di estensioni di chrome, che limita le capacità di blocco di strumenti come ublock origin. Raymond Hill, lo sviluppatore di ublock origin, ha stimato che l'efficacia del blocco si riduca di circa il 30-40% sotto quei vincoli. shields, essendo parte del browser, non dipende da manifest v3 e non ne risente.
manifest v3 [mv3] è il formato con cui le estensioni di chrome vengono scritte e controllate dal browser. non cambia solo qualche permesso: cambia l'architettura:
- in mv2 un'estensione poteva intercettare ogni richiesta di rete con `webRequest` in modalità bloccante, e decidere con il proprio codice se lasciarla passare.
- in mv3 questa modalità non è più disponibile per le estensioni normali. al suo posto c'è `declarativeNetRequest`: l'estensione consegna a chrome una lista di regole [per esempio "blocca questo dominio"] e il browser le applica da solo.
- le pagine di background persistenti diventano service worker, che chrome può sospendere quando non servono.

google presenta tutto questo come un guadagno di privacy e prestazioni, ed è fattualmente vero.. però solo in parte: le regole valutate dal browser sono più veloci e non richiedono permessi sugli host, ma il costo è la flessibilità. con le regole dichiarative ci sono dei tetti al numero di regole, e ublock origin lite, la versione per mv3, non accetta liste di filtri personalizzate e non può aggiornare i filtri indipendentemente dall'estensione.

per brave la situazione è diversa: shields non è un'estensione, quindi non dipende da mv2 o mv3. in più brave ospita sui propri server alcune estensioni mv2, ublock origin completo compreso, installabili da `brave://settings/extensions/v2`. è una scelta di brave e non un obbligo, quindi la scelta se utilizzarle o meno è lasciata in mano all'utente.

## i vantaggi dell'ecosistema e la scelta consapevole sull'utilizzo dei propri dati

passare a brave non è gratis, anche se non costa nulla in denaro.

- l'integrazione con l'account google è meno immediata [sincronizzazione, profili, password]. brave ha la sua sincronizzazione, ma è un sistema separato [e obiettivamente, pur funzionando, non si avvicina all'immediatezza di google chrome]
- brave include funzioni che molti non vogliono: wallet di criptovalute, bat [basic attention token] e strumenti di intelligenza artificiale. sono le prime cose che disattivo non appena installo il browser, ma è comunque una seccatura
- la storia dell'azienda ha qualche ombra: nel 2020 si scoprì che brave aggiungeva un codice di affiliazione agli URL di alcuni siti di criptovalute digitati dagli utenti. l'azienda ha corretto il comportamento, ma resta comunque un precedente piuttosto controverso
- il modello di business dipende ancora dalla pubblicità e da un token proprio, quindi non è una scelta priva di interessi o completamente etica
- alcuni siti, pochi, possono rompersi con shields attivo. basta disattivarlo per quel sito, ma è un attrito l'utilizzo di chrome bypassa senza interazione alcuna [un po' come i siti ottimizzati per internet explorer 6 fino a qualche decina di anni fa]

## il costo reale del passaggio

in pratica il costo è basso: brave è basato su chromium [blink], quindi le estensioni del chrome web store si installano senza problemi, e importare segnalibri, cronologia e password richiede pochi minuti. il vero costo è un po' di tempo per le impostazioni e la rinuncia a qualche comodità dell'ecosistema google.
per chi vuole meno tracciamento e un blocco degli annunci che non dipende dalle scelte di google, il rapporto costi/benefici è favorevole: si cambia poco e si guadagna molto in privacy predefinita. per chi vive dentro i servizi google e usa il browser soprattutto per quelli, usare brave al posto di chrome è una scelta ovviamente controintuitiva.
e se le funzioni extra o il precedente controverso di brave sollevano perplessità, esistono comunque [e fortunatamente, aggiungerei] anche altre strade [firefox senza dubbio], ma questo è un altro discorso.

## nota di colore

ricordo ancora i primi tempi in cui chrome arrivò su android, quando il vecchio android market era appena diventato google play store. inserendo la parola "chrome" nella barra di ricerca per installare il browser, il primo risultato che veniva proposto era l'ebook de *La notte che bruciammo Chrome*, la raccolta di racconti sci-fi cyberpunk di William Gibson.
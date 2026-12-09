---
layout: post
title: "da chrome a brave: costi e benefici"
date: 2026-12-09
lang: it
ref: chrome-to-brave
description: "da chrome a brave: costi e benefici"
article: true
categories: [browser, privacy]
---

chrome e brave usano lo stesso motore [chromium], quindi la domanda non è quale dei due sia più veloce a renderizzare una pagina. la domanda vera è: cosa cambia nella vita di tutti i giorni se si passa dall'uno all'altro, e cosa si perde nel farlo.

## cosa si guadagna

la differenza principale sono le impostazioni predefinite. brave blocca annunci e tracker senza che si debba installare nulla, grazie a shields [una funzione integrata nel browser, non un'estensione]. chrome, invece, lascia questo compito alle estensioni.

e qui c'è il punto che pesa di più. google sta portando avanti manifest v3, il nuovo modello di estensioni di chrome, che limita le capacità di blocco di strumenti come ublock origin. raymond hill, lo sviluppatore di ublock origin, ha stimato che l'efficacia del blocco si riduca di circa il 30-40% sotto quei vincoli. shields, essendo parte del browser, non dipende da manifest v3 e non ne risente.

sul fronte delle prestazioni bisogna essere onesti. brave dichiara meno uso di cpu e ram e caricamenti più rapidi rispetto a chrome, ma sono numeri pubblicati da brave stessa, su un solo sistema operativo, e lo stesso studio non trova differenze significative nei benchmark di javascript. la parte reale del vantaggio è che, bloccando script e tracker, il browser ha semplicemente meno roba da caricare.

## cosa si perde, o si accetta

passare a brave non è gratis, anche se non costa nulla in denaro.

- l'integrazione con l'account google è meno immediata [sincronizzazione, profili, password]. brave ha la sua sincronizzazione, ma è un sistema separato.
- brave include funzioni che molti non vogliono: wallet di criptovalute, bat [basic attention token] e strumenti di intelligenza artificiale. si possono disattivare, ma sono lì.
- la storia dell'azienda ha qualche ombra. nel 2020 si scoprì che brave aggiungeva un codice di affiliazione agli url di alcuni siti di criptovalute digitati dagli utenti. l'azienda ha corretto il comportamento, ma resta un precedente.
- il modello di business dipende ancora dalla pubblicità e da un token proprio, quindi non è una scelta priva di interessi.
- alcuni siti, pochi, possono rompersi con shields attivo. basta disattivarlo per quel sito, ma è un attrito che con chrome non c'è.

## il costo reale del passaggio

in pratica il costo è basso. brave è basato su chromium, quindi le estensioni del chrome web store si installano senza problemi, e importare segnalibri, cronologia e password richiede pochi minuti. il vero costo è un po' di tempo per le impostazioni e la rinuncia a qualche comodità dell'ecosistema google.

## il bilancio

per chi vuole meno tracciamento e un blocco degli annunci che non dipende dalle scelte di google, il rapporto costi/benefici è favorevole: si cambia poco e si guadagna molto in privacy predefinita. per chi vive dentro i servizi google e usa il browser soprattutto per quelli, il vantaggio è più sottile e il passaggio ha meno senso.

e se le funzioni extra di brave non convincono, esistono altre strade [firefox, o un browser chromium senza crypto], ma questo è un altro discorso.
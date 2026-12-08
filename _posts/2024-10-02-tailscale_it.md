---
layout: post
title: "TailScale come layer di sicurezza contro il furto di dati"
date: 2024-10-02 12:00:00 +0100
lang: it
ref: tailscale
description: "TailScale come layer di sicurezza contro il furto di dati"
article: true
categories:
  - tailscale
  - android
  - PC
---

stasera ho imparato che c'è un baco sui sistemi di protezione e sicurezza di google che consente ad un attaccante di poter accedere ad un account google semplicemente aprendo la pagina di login utilizzando un browser che abbia memorizzato i cookie del proprietario della email.
per ottenere tali cookie è sufficiente disegnare un malware che consenta di esportare verso un server esterno o un indirizzo di posta elettronica i dati della vittima, in questo caso i cookie memorizzati sul PC dai vari browser.
una volta che l'attaccante dispone di tali dati, gli sarà sufficiente importarli sulla propria macchina, fare refresh [F5] sul proprio browser e magicamente sarà loggato all'interno dell'account della vittima.

stasera ho imparato che il meccanismo di sessione basato sui cookie di google ha un limite di sicurezza strutturale: un attaccante può accedere a un account google semplicemente aprendo la pagina di login con un browser che abbia memorizzato i cookie del proprietario dell'email, senza bisogno di password né di verifica in due passaggi.
per ottenere tali cookie è necessario che la vittima sia già infetta: basta che il malware sia progettato per esportare verso un server esterno o un indirizzo di posta elettronica i dati della vittima, in questo caso i cookie memorizzati sul PC dai vari browser.
una volta che l'attaccante dispone di tali dati, gli sarà sufficiente importarli sulla propria macchina, fare refresh [F5] sul proprio browser e magicamente sarà loggato all'interno dell'account della vittima.

c'è stato un tempo in cui tenevo [un blog nerd](http://web.archive.org/web/20081216032134/http://www.deviantdark.altervista.org/){:target="_blank"}.
avevo iniziato da qualche tempo a usare macchine con GNU/Linux e mi ero appassionato a tutte quelle diatribe rispetto al software libero. mi ero trasformato in un testimone di geova ma con connotati di gran lunga meno spirituali.
e ogni volta che raggiungevo un successo nell'utilizzo di un sistema operativo diverso da windows, ne tenevo nota nel mio blog, e riportavo passo passo tutto ciò che avevo dovuto digitare da terminale per, che ne so, installare i driver della VGA ATI sul mio computer. questo perché mi capitava spesso di dover formattare il disco fisso e reinstallare il sistema operativo da zero. così facendo, potevo semplicemente accedere a internet e leggere all'interno del mio blog le varie guide che mi servivano per configurare la mia macchina.
e la cosa interessante era che c'era pure gente che mi seguiva e commentava i miei post.
non tantissimi, in vero, ma comunqe più di quanto non abbia mai interagito poi con l'arrivo dei social network. ma quello è un altro discorso..
in ogni caso, oggi ho scoperto questa cosa, e in un rigurgito di tempi ormai passati, mi è venuta voglia di scrivere qui anche la soluzione a questo tipo di falla che, nonostante sia stata esposta ormai da 6 anni, non è ancora stata patchata da google.
prima di scoprire questa cosa stasera, stamattina mi sono cimentato nell'installazione e configurazione di una VPN privata.
il software si chiama tailscale, e su internet si trovano diverse guide e video per la configurazione sui vari sistemi operativi.
in buona sostanza, un dispositivo connesso alla rete domestica funzionerà da gateway per il traffico rimbalzato sugli altri dispositivi che si connettono, appunto, al gateway che filtra tutti i loro dati.
installando tailscale sul dispositivo che funzionerà da gateway, su quest'ultimo si imposterà il ruolo di exit node e tutti gli altri dispositivi [PC, tablet, smartphone, iphone, Mac] che installeranno tailscale, configureranno il traffico inviato dal proprio dispositivo e lo instraderanno verso l'exit node, che sarà l'unico a comunicare con la rete del provider.
in questo modo qualsiasi attaccante volesse infettare con un malware il dispositivo connesso alla rete del provider, si ritroverebbe con dei cookie non validi, o comunque sui quali la vittima non ha mai effettuato l'accesso al proprio account.
a tal proposito, dal momento che io utilizzo un vecchio smartphone android come gateway ed exit node, una volta effettuato il login sul play store per scaricare l'app di tailscale, ho provveduto infine a rimuovere l'account google configurato sul telefono android.
ché la prudenza non è mai troppa.
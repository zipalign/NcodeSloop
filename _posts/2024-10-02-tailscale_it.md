---
layout: post
title: "tailscale, una vpn privata e il furto dei cookie di sessione"
date: 2024-06-02
lang: it
ref: tailscale
description: "tailscale, una vpn privata e il furto dei cookie di sessione"
article: true
categories: [tailscale, android, PC]
---

## limite di sicurezza degli account google

stasera ho imparato che il meccanismo di sessione basato sui cookie di google ha un limite di sicurezza strutturale: un attaccante può accedere a un account google semplicemente importando in un browser i cookie di sessione del proprietario dell'account, senza bisogno di password né di verifica in due passaggi.

per ottenere tali cookie è necessario che la vittima sia già infetta: basta che il malware sia progettato per esportare verso un server esterno o un indirizzo di posta elettronica i dati della vittima, in questo caso i cookie memorizzati sul PC dai vari browser.

una volta che l'attaccante dispone di tali dati, gli sarà sufficiente importarli sulla propria macchina, fare refresh [F5] sul proprio browser e magicamente sarà loggato all'interno dell'account della vittima. questa tecnica è conosciuta come session hijacking. alcuni malware sfruttano inoltre un endpoint non documentato di google, chiamato multilogin, per rigenerare cookie già scaduti, e in questo modo l'accesso può persistere anche dopo un cambio di password.

## nostalgia canaglia

c'è stato un tempo in cui tenevo [un blog nerd](http://web.archive.org/web/20081216032134/http://www.deviantdark.altervista.org/){:target="_blank"}.
avevo iniziato da qualche tempo a usare macchine con GNU/Linux e mi ero appassionato a tutte quelle diatribe rispetto al software libero. mi ero trasformato in un testimone di geova ma con connotati di gran lunga meno spirituali.

e ogni volta che raggiungevo un successo nell'utilizzo di un sistema operativo diverso da windows, ne tenevo nota nel mio blog, e riportavo passo passo tutto ciò che avevo dovuto digitare da terminale per, che ne so, installare i driver della VGA ATI sul mio computer. questo perché mi capitava spesso di dover formattare il disco fisso e reinstallare il sistema operativo da zero. così facendo, potevo semplicemente accedere a internet e leggere all'interno del mio blog le varie guide che mi servivano per configurare la mia macchina.

e la cosa interessante era che c'era pure gente che mi seguiva e commentava i miei post.
non tantissimi, in vero, ma comunque più di quanto non abbia mai interagito poi con l'arrivo dei social network. ma quello è un altro discorso..

in ogni caso, oggi ho scoperto questa cosa, e in un rigurgito di tempi ormai passati, mi è venuta voglia di scrivere qui anche cosa si può fare, e cosa invece no, contro questo tipo di falla. la tecnica è stata scoperta a ottobre 2023 e resa pubblica a dicembre dello stesso anno. google ha dichiarato di aver messo in sicurezza gli account compromessi, e ad aprile di quest'anno ha annunciato una protezione che lega la sessione al dispositivo, ma è ancora in fase sperimentale, quindi il problema di fondo resta.

## cosa non fa tailscale

prima di scoprire questa cosa stasera, stamattina mi sono cimentato nell'installazione e configurazione di una VPN privata.
il software si chiama [tailscale](https://tailscale.com/){:target="_blank"}, e su internet si trovano diverse guide e video per la configurazione sui vari sistemi operativi.

in buona sostanza, un dispositivo connesso alla rete domestica può funzionare da exit node: gli altri dispositivi [PC, tablet, smartphone, iphone, Mac] che installano tailscale possono scegliere di instradare verso di lui il proprio traffico internet, e sarà l'exit node a uscire verso la rete del provider. non è automatico: ogni dispositivo deve selezionarlo.

all'inizio avevo pensato che questo potesse proteggermi anche dal furto dei cookie, ma ragionandoci è evidente che non è così. il malware non intercetta i cookie in rete: li legge direttamente dal browser, sul PC infetto, e li spedisce al proprio server. quella che fa da exit node non è una barriera, e i cookie rubati restano perfettamente validi, perché sono quelli della sessione reale.

tailscale resta comunque utile per altro: cifrare il traffico quando mi collego da reti di cui non mi fido e raggiungere da fuori i dispositivi di casa. ma contro questo specifico attacco non serve.

## cosa serve davvero

- tenere pulito il PC, perché è lì che il cookie viene rubato
- se sospetto un'infezione, andare nella pagina dei dispositivi dell'account google e disconnettere o revocare le sessioni: secondo google, una sessione revocata non può essere ripristinata con i cookie rubati
- cambiare la password, ma sapendo che da sola non basta se il cookie è già stato rigenerato

a tal proposito, dal momento che io utilizzo un vecchio smartphone android come gateway ed exit node, una volta effettuato il login sul play store per scaricare l'app di tailscale, ho provveduto infine a rimuovere l'account google configurato sul telefono android. non protegge gli altri dispositivi, ma su un telefono sempre acceso e collegato alla rete riduce quanto c'è da rubare se dovesse infettarsi.
ché la prudenza non è mai troppa.
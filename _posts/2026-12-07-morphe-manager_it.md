---
layout: post
title: "morphe-manager: ripensare il sistema di patching su android"
date: 2026-12-07 12:00:00 +0100
lang: it
ref: morphe-manager
description: "morphe-manager: ripensare il sistema di patching su android"
article: true
categories: [android, sideloading]
---

## da ReVanced a Morphe
c'è stato un periodo nel mondo android in cui fremevano i rilasci di app *patchate*, in particolar modo quelle relative ai servizi di streaming più popolari come spotify e youtube. il team di sviluppatori più attivo in tal senso rispondeva al nome di *vanced*, successivamente *re-vanced*.
erano diventati talmente popolari, che erano state create addirittura delle pagine web *esca* con nomi simili a quello originale, che pubblicavano a loro volta app patchate ma di dubbio contenuto [degli .apk sì funzionanti, ma con al loro interno probabilmente codice malevolo].
ho sempre seguito da una distanza relativamente ragguardevole le vicende che interessavano il team, mi limitavo a usufruire della loro app per youtube in modo da non avere blocchi pubblicitari, interruzione della riproduzione senza l'app in primo piano o altre fantastiche noie derivanti dal fatto che non volessi ingrassare oltremodo l'azienda di mountain view, che prova in ogni modo a puntare allo sfinimento dell'utente pur di scucirgli qualche spiccio per l'abbonamento premium [*vuoi sapere quanto vale la tua auto?* è diventato ormai un [meme]({{ '/assets/files/morphe-manager/meme.png' | relative_url }}){: .image-popup } su reddit italia].
non conosco nel dettaglio cosa sia successo all'interno del team revanced, ma in concomitanza con la dichiarazione di guerra lanciata da spotify nei confronti della loro app patchata per skippare la pubblicità [giusto per identificare un lasso temporale, i due eventi potrebbero benissimo essere svincolati e non avere alcuna correlazione] lo sviluppo delle app da parte del team sotto il nome revanced ha smesso di esistere.
alcuni degli sviluppatori più attivi hanno ricostruito da zero un nuovo progetto, e un sistema di patching completamente nuovo rispetto a quanto fosse in essere con revanced.
è così che è nato [morphe](https://morphe.software/){:target="_blank"}.

## Cos'è morphe-manager
a differenza dei singoli file .apk *moddati* per funzionare direttamente dopo l'installazione, morphe ha un centro di controllo chiamato morphe-manager.
di default vengono già inserite nel suo database interno delle patch che consentono di modificare 3 applicazioni: reddit, youtube e youtube music.
grazie a queste patch c'è la possibilità di utilizzare come base il file .apk ufficiale dell'applicazione, e poi applicare delle modifiche tese a migliorarne l'utilizzo. nel caso specifico di youtube, ad esempio, si può ottenere un'infinità di personalizzazioni: dalla riproduzione in background alla rimozione della pubblicità; dalla personalizzazione del feed a altre modifiche estetiche.
dal momento che youtube è un prodotto google, la stragrande maggioranza degli utenti lo utilizza col suo account per salvare playlist, canali, ecc..
morphe offre la possibilità di effettuare il login all'app tramite [microG RE](https://github.com/MorpheApp/MicroG-RE){:target="_blank"}, un'altra applicazione fondamentale nel processo di mitigazione del tracciamento e data collection da parte di google. è sufficiente effettuare l'accesso in microG con le proprie credenziali google, e si può usufruire di un'esperienza di youtube molto più pulita e scevra da distrazioni o cose inutili.
ma questa è solo la punta dell'iceberg.
grazie al contributo di sviluppatori indipendenti o appassionati, è possibile importare nel morphe-manager altre sorgenti di patch, al fine di ampliare il database di supporto. e la stragrande maggioranza di queste sorgenti è pubblicata su github, con codice aperto e ispezionabile, così da poter individuare presto la presenza di eventuali script malevoli e abbassare di molto la soglia di rischio.
è stato messa a disposizione una [pagina web](https://morphe-patches.software/#apps:new){:target="_blank"} con la lista delle patch disponibili, suddivise per singole app.

## La nuova frontiera nella mitigazione della raccolta dati da parte dei GAFAM
la cosa estremamente interessante per me però è questa: sto cercando da tempo di sostituire l'utilizzo di alcune app avide di dati con delle controparti più etiche o che quantomeno non effettuino una profilazione costante sulla mia persona.
esistono però delle app che, pur avendo delle alternative abbastanza valide, mi costringono a scendere a compromessi che mi pregiudicano l'utilizzo e/o l'esperienza utente [le volgarmente dette UX/UI]. una di queste è senza dubbio la navigazione tramite google maps.
ma fortunatamente è venuto in mio soccorso lo sviluppatore bearinmind, che con le sue patch mi ha permesso di mitigare [e non poco] la raccolta dei miei dati su un'applicazione così importante e *sensibile* come google maps.
ecco [l'elenco delle funzioni]({{ '/assets/files/morphe-manager/gmaps-patches.png' | relative_url }}){: .image-popup } che le sue patch mi hanno consentito di applicare.

queste patch mi consentono di utilizzare google maps senza effettuare l'accesso al mio account google [sarebbe comunque possibile lo stesso tramite microG], e in questo modo la raccolta dati sui miei spostamenti, i luoghi visitati e gli orari in cui sono a casa viene decisamente ridotta.
sorgeva però un problema: l'app [non essendo stata installata tramite canali ufficiali] non compariva nella lista di app compatibili con android auto, facendo fare alla navigazione in macchina un salto indietro nel tempo di una decina di anni, quando ancora dovevamo affidarci al display del telefono per ottenere le indicazioni sul percorso.
ma fortunatamente, anche in questo caso, c'è una [sorgente di patch]({{ '/assets/files/morphe-manager/aa-patches.png' | relative_url }}){: .image-popup } che risolve questo problema.

per applicare queste ultime patch, però, è mandatorio avere i **permessi di root** sul proprio dispositivo. l'installazione dell'.apk modificato di android auto non può avvenire senza di quelli, dal momento che si tratta di un'app di sistema.
procedendo all'installazione tramite root-mount però, le patch possono essere applicate e android auto riconosce finalmente l'app modificata, facendola comparire nel [launcher di android auto]({{ '/assets/files/morphe-manager/aa-launcher.png' | relative_url }}){: .image-popup }.
si capisce che si tratta dell'app *ungoogled* dal momento che l'icona ha toni celesti anziché quelli dell'app originale.

## Le incertezze sul futuro

con l'inizio del nuovo anno, AD 2027, google apporterà una stretta significativa al sideloading delle app [l'installazione fuori dai canali ufficiali]. queste modifiche ovviamente riguarderanno tutti i dispositivi google certified, quindi la quasi totalità dei telefoni android in circolazione. gli unici che non verranno impattati da questa stretta saranno i dispositivi con un OS android *vanilla* o AOSP-based, come grapheneOS o lineageOS.
dapprincipio non sarà un big deal: basterà entrare nelle [opzioni sviluppatore]({{ '/assets/files/morphe-manager/2027_1.jpeg' | relative_url }}){: .image-popup }, abilitare il [flag]({{ '/assets/files/morphe-manager/2027_2.jpeg' | relative_url }}){: .image-popup } per il sideloading [specificando che non si sta operando sotto dettatura di qualcuno che prova a [scammarci]({{ '/assets/files/morphe-manager/2027_3.jpeg' | relative_url }}){: .image-popup }] e attendere [24 ore]({{ '/assets/files/morphe-manager/2027_4.jpeg' | relative_url }}){: .image-popup } dopo il riavvio del dispositivo. una volta trascorso quel lasso di tempo, tornerà tutto come prima.
ma il punto è un altro, e solleva grandi preoccupazioni: questo è solo il primo passo verso una restrizione arbitraria dell'utilizzo degli utenti sul proprio hardware. nulla mi toglie dalla testa che, presto o tardi [più presto che tardi] google estenderà questa restrizione e toglierà il periodo di cooldown di 24 ore, rendendo il sideloading su android di fatto impossibile.
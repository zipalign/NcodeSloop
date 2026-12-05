<p align="center">
  <a href="https://zipalign.github.io/NcodeSloop/">
    <img src="assets/readme-banner.svg" alt="./NcodeSloop_" width="100%">
  </a>
</p>

<p align="center">
  <a href="https://zipalign.github.io/NcodeSloop/"><img alt="sito online" src="https://img.shields.io/badge/sito-online-33ff66?style=flat-square&labelColor=050805"></a>
  <img alt="jekyll" src="https://img.shields.io/badge/jekyll-github_pages-33ff66?style=flat-square&labelColor=050805">
  <img alt="lingue" src="https://img.shields.io/badge/lingue-it_%7C_en-33ff66?style=flat-square&labelColor=050805">
  <img alt="tema" src="https://img.shields.io/badge/tema-dark_%7C_light-33ff66?style=flat-square&labelColor=050805">
  <img alt="software libero" src="https://img.shields.io/badge/foss-sempre-33ff66?style=flat-square&labelColor=050805">
</p>

---

## ./cos'è

**NcodeSloop** è un sito statico dedicato a cybersecurity, ux/ui etica, software libero e sovranità digitale.
strumenti aperti, interfacce rispettose, controllo nelle mani dell'utente.

🔗 **[zipalign.github.io/NcodeSloop](https://zipalign.github.io/NcodeSloop/)**

## ./obiettivi

- mitigare la raccolta di dati da parte dei GAFAM
- trovare alternative valide ai software mainstream
- privacy, controllo e cifratura

## ./caratteristiche

- **bilingue** — italiano e inglese, con inglese come lingua predefinita e scelta salvata nel browser
- **tema chiaro/scuro** — dark di default, preferenza salvata in `localStorage`
- **articoli tradotti** — ogni post ha una versione it e en collegate dallo stesso `ref`
- **estetica terminale** — font JetBrains Mono, scanline, glow verde e titolo in typewriter
- **nessun tracker** — solo html, css e javascript vanilla, senza dipendenze lato client

## ./struttura

```text
NcodeSloop/
├── _layouts/
│   ├── default.html      # layout base: barra, hero, footer, script
│   └── post.html         # layout degli articoli
├── _posts/               # articoli (un file per lingua)
├── assets/
│   ├── style.css         # stile e temi
│   ├── files/            # script, immagini e file scaricabili dei post
│   ├── gafam.png         # lightbox gafam (tema scuro)
│   ├── gafam_light.png   # lightbox gafam (tema chiaro)
│   ├── welcome.png       # immagine home (tema scuro)
│   ├── welcome_light.png # immagine home (tema chiaro)
│   └── readme-banner.svg # banner di questo readme
├── index.html            # homepage con griglia articoli
└── whoami.html           # pagina ./whoami?
```

## ./scrivere un articolo

crea un file in `_posts/` chiamato `AAAA-MM-GG-titolo_it.md` e la sua traduzione `AAAA-MM-GG-titolo_en.md`.
le due versioni devono avere lo **stesso `ref`**, così il cambio lingua porta alla traduzione.

```yaml
***
layout: post
title: "titolo dell'articolo"
date: 2026-12-04 12:00:00 +0100
lang: it
ref: nome-articolo
description: "descrizione breve"
article: true
categories:
  - howto
  - whatsapp
***
```

i file da scaricare vanno in `assets/files/` e si linkano con:

```markdown
[scarica lo script]({{ '/assets/files/nome-file.py' | relative_url }}){:target="_blank"}
```

per percorsi e nomi di file nel testo si usa la classe dedicata:

```html
/percorso/del/file
```

## ./sviluppo in locale

```bash
bundle install
bundle exec jekyll serve
```

poi apri `http://localhost:4000/NcodeSloop/`.
il deploy è automatico: ad ogni push su `main`, github pages rigenera il sito.

## ./stack

| componente | scelta |
| --- | --- |
| generatore | jekyll |
| hosting | github pages |
| front-end | html, css, javascript vanilla |
| font | jetbrains mono |
| contenuti | markdown (kramdown) |

---

<p align="center">
  <code>./NcodeSloop &copy; 2026</code>
</p>
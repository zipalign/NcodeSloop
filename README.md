<p align="center">
  <a href="https://zipalign.github.io/NcodeSloop/">
    <img src="assets/readme-banner.svg" alt="./NcodeSloop_" width="100%">
  </a>
</p>

<p align="center">
  <a href="https://zipalign.github.io/NcodeSloop/"><img alt="site online" src="https://img.shields.io/badge/site-online-0f5c28?style=flat-square&labelColor=050805"></a>
  <img alt="jekyll" src="https://img.shields.io/badge/jekyll-github_pages-0f5c28?style=flat-square&labelColor=050805">
  <img alt="languages" src="https://img.shields.io/badge/languages-it_%7C_en-0f5c28?style=flat-square&labelColor=050805">
  <img alt="theme" src="https://img.shields.io/badge/theme-dark_%7C_light-0f5c28?style=flat-square&labelColor=050805">
  <img alt="FOSS" src="https://img.shields.io/badge/prefer-FOSS-0f5c28?style=flat-square&labelColor=050805">
</p>

---

## ./what is it

**NcodeSloop** is a static site dedicated to cybersecurity, ethical ux/ui, free and open source software and digital sovereignty.
open tools, respectful interfaces, control in the hands of the user.

🔗 **[zipalign.github.io/NcodeSloop](https://zipalign.github.io/NcodeSloop/)**

## ./goals

- mitigate data collection by GAFAM
- find viable alternatives to mainstream software
- privacy, control and encryption

## ./features

- **bilingual** — italian and english, with english as the default language and the choice saved in the browser
- **light/dark theme** — dark by default, preference saved in `localStorage`
- **translated articles** — every post has an it and en version linked by the same `ref`
- **terminal aesthetic** — jetbrains mono font, scanlines, green glow and typewriter title
- **no trackers** — only html, css and vanilla javascript, with no client-side dependencies

## ./structure

```text
NcodeSloop/
├── _layouts/
│   ├── default.html      # base layout: topbar, hero, footer, scripts
│   └── post.html         # article layout
├── _posts/               # articles (one file per language)
├── assets/
│   ├── style.css         # styling and themes
│   ├── files/            # scripts, images and downloadable files for posts
│   └── readme-banner.svg # banner for this readme
├── index.html            # homepage with article grid
└── whoami.html           # ./whoami? page
```

## ./writing an article

create a file in `_posts/` named `YYYY-MM-DD-title_it.md` and its translation `YYYY-MM-DD-title_en.md`.
the two versions must have the **same `ref`**, so switching language takes you to the translation.

```yaml
***
layout: post
title: "article title"
date: 2026-12-04 12:00:00 +0100
lang: it
ref: article-name
description: "short description"
article: true
categories:
  - howto
  - whatsapp
***
```

downloadable files go in `assets/files/` and are linked like this:

```markdown
[download the script]({{ '/assets/files/file-name.py' | relative_url }}){:target="_blank"}
```

for paths and file names in the text, use the dedicated class:

```html
/path/to/file
```

## ./local development

```bash
bundle install
bundle exec jekyll serve
```

then open `http://localhost:4000/NcodeSloop/`.
deployment is automatic: on every push to `main`, github pages rebuilds the site.

## ./stack

| component | choice |
| --- | --- |
| generator | jekyll |
| hosting | github pages |
| front-end | html, css, vanilla javascript |
| font | jetbrains mono |
| content | markdown (kramdown) |

---

<p align="center">
  <code>./NcodeSloop &copy; 2026</code>
</p>
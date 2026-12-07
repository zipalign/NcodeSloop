<p align="center">
  <a href="https://zipalign.github.io/NcodeSloop/">
    <img src="assets/readme-banner.svg" alt="./NcodeSloop |" width="100%">
  </a>
</p>

<p align="center">
  <a href="https://zipalign.github.io/NcodeSloop/">
  <a href="https://zipalign.github.io/NcodeSloop/"><img alt="site online" src="https://img.shields.io/badge/site-online-0f5c28?style=flat-square&labelColor=050805"></a>
  <img alt="jekyll" src="https://img.shields.io/badge/jekyll-github_pages-0f5c28?style=flat-square&labelColor=050805">
  <img alt="languages" src="https://img.shields.io/badge/languages-it_%7C_en-0f5c28?style=flat-square&labelColor=050805">
  <img alt="theme" src="https://img.shields.io/badge/theme-dark_%7C_light-0f5c28?style=flat-square&labelColor=050805">
  <img alt="FOSS" src="https://img.shields.io/badge/prefer-FOSS-0f5c28?style=flat-square&labelColor=050805">
</p>

---

## ./what is it

**NcodeSloop** is a static site dedicated to cybersecurity, ethical UX/UI, free and open source software and digital sovereignty.

Open tools, respectful interfaces, control in the hands of the user.

🔗 **[zipalign.github.io/NcodeSloop](https://zipalign.github.io/NcodeSloop/)**

## ./goals

- Reduce dependence on data-harvesting platforms
- Explore practical alternatives to mainstream software
- Promote privacy, user control and encryption
- Document tools, workflows and security practices in a clear, accessible way

## ./features

- **Bilingual interface** — Italian and English, with English as the default language and the choice saved in the browser
- **Light and dark themes** — system-aware by default, with the manual preference saved in `localStorage`
- **Translated articles** — every post has an `it` and `en` version linked by the same `ref`
- **Terminal-inspired design** — JetBrains Mono, scanlines, green glow, typewriter title and terminal-style code blocks
- **Readable code** — inline code and extended code blocks use JetBrains Mono; extended blocks use a dark terminal-style surface with horizontal scrolling
- **Custom scrollbars** — scrollbar colors follow the active light or dark theme
- **No trackers** — only HTML, CSS and vanilla JavaScript, with no client-side dependencies

## ./structure

```text
NcodeSloop/
├── _layouts/
│   ├── default.html      # base layout: topbar, hero, footer, scripts
│   └── post.html         # article layout
├── _posts/               # articles (one file per language)
├── assets/
│   ├── style.css         # styling, themes, scrollbars and code blocks
│   ├── files/            # scripts, images and downloadable files for posts
│   └── readme-banner.svg # banner for this readme
├── index.html            # homepage with article grid
└── whoami.html           # ./whoami? page
```

## ./stack

| component | choice |
| --- | --- |
| generator | Jekyll |
| hosting | GitHub Pages |
| front-end | HTML, CSS, vanilla JavaScript |
| typography | JetBrains Mono |
| content | Markdown, Kramdown |
| themes | Dark and light, persisted in `localStorage` |

## ./local development

```bash
bundle install
bundle exec jekyll serve
```

Then open:

```text
http://127.0.0.1:4000/NcodeSloop/
```

## ./publishing

The site is published through GitHub Pages. Commit the changes with GitHub Desktop and push to `main`; GitHub Pages builds the Jekyll site automatically.

---

<p align="center">
  <code>./NcodeSloop &copy; 2026</code>
</p>
# Linear Regression: Hugo lecture site

Lecture notes and slides on **Linear Regression** (simple & multiple regression, residuals, R², normal equation,
stochastic / batch / mini-batch gradient descent), by **Zeyam Hussain**.
Built from `Linear_Regression_1.pptx` with a custom theme, `lr-slides`.

## Run locally
```bash
hugo server -D          # http://localhost:1313
hugo --gc --minify      # production build -> ./public
```
Needs Hugo >= 0.123 (extended not required). Set `baseURL` in `hugo.toml` before deploying.

## What you get
- **Home**: title, author, outline and chapter cards
- **10 chapter pages** (`content/chapters/`), each slide as a card with a click-to-zoom viewer and expandable slide text
- **/present/**: full-screen presenter (`→ ←` navigate, `F` full screen, `G` go to slide, `#12` deep-links to slide 12)
- Dark/light toggle, responsive layout, print stylesheet

## Layout
```
hugo.toml                 site config (author, institution, menus)
content/chapters/*.md     one page per chapter, using {{< slide N >}}
data/slides.json          slide titles + extracted text (author name already replaced)
static/slides/*.webp      slide images (old author e-mail removed from the footer)
themes/lr-slides/         layouts, shortcode, CSS, JS
scripts/build_content.py  regenerates data, images and chapters from the PPTX/PDF
```
Change the author in `hugo.toml` (`params.author`) and chapter front matter.

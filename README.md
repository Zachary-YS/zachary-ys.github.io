# zachary-ys.github.io

Personal academic homepage of Yingsheng Zhang (张颖盛). Plain HTML + CSS + a few lines of JS, no build step.

Style: Japanese woodblock (ukiyo-e) editorial layout on washi paper, with oil-paint sunset tones.
Palette is about 70% washi `#F3ECD8`, 22% ukiyo indigo `#1E4663`, 8% seal vermilion `#CC3B2E`, plus an ochre brush `#E8B56A`.
Vermilion grounds: `.zhu-brush` (washi text on an opaque red brush, hero phrase), `.seal-label` / `.zhu-seal` / honors tabs
(framed seal labels), `.zhu` (translucent red brush under the lower half of key phrases).
Typefaces (Google Fonts): Source Serif 4 for Latin text, Noto Serif SC for Chinese, Cormorant Garamond italic for numerals and accents.

Live at: https://zachary-ys.github.io/

## Structure

```
index.html        the whole site (profile, news, publications, experience, honors)
stylesheet.css    styles; colors live in the :root block at the top
images/           portrait.jpg (700x800 crop of Desktop/cv/photo.jpg), paper thumbnails, favicon.svg
                  hero-sunset-1200.jpg / -2200.jpg  the beach-sunset-seagull painting in the hero card
                  paper.jpg  seamless washi tile (page background), brush.png  ochre brush under section titles
                  brush-zhu.png / brush-red.png  opaque and translucent vermilion brush grounds
                  world-dots.svg  dot-matrix world map for the visitor card (viewBox 720x284, lon/lat x2, lat 84..-58)
images/src/       hero-sunset.svg and gen_hero.py (painting), gen_map.py (world map), brush-*.html (brush grounds)
files/            cv_yingsheng_zhang.pdf
.nojekyll         tells GitHub Pages to serve files as-is
```

## Editing

- Add a news item: copy one `<li class="news-item">` inside `<ul class="news-list">`, newest first. Items after the first six get `news-extra` and are hidden behind the "All news" button.
- Add a paper: copy one `<article class="pub-item">` block. Thumbnail goes in `images/`, shown in a 3:2 box.
  To use a looping video instead of an image, replace the `<img>` with
  `<video autoplay loop muted playsinline><source src="images/xxx.mp4" type="video/mp4"></video>`.
- Update the CV: overwrite `files/cv_yingsheng_zhang.pdf`.
- Redraw the painting: edit `images/src/gen_hero.py`, run `python3 images/src/gen_hero.py images/src/hero-sunset.svg`,
  open the SVG in Chrome at 2200x990, screenshot it, then save 2200px (quality ~68) and 1200px (quality ~82) JPEGs.
- Visitor map: the script at the bottom of index.html asks get.geojs.io (fallback ipwho.is) for the visitor's
  approximate location and draws a red dot plus an arc to Beijing. It is per visitor and nothing is stored.
  For a cumulative map of all visitors, register the site at clustrmaps.com or mapmyvisitors.com and put their
  widget script inside `.vmap`.
- Redraw the map: `python3 -I images/src/gen_map.py ne_110m_land.geojson images/world-dots.svg`
  (Natural Earth 110m land GeoJSON).
- Redraw a brush: open `images/src/brush-*.html` in headless Chrome at 800x110 with a transparent background,
  screenshot, then crop the PNG to its painted area.
- Preview locally: `python3 -m http.server 8000` in this folder, then open http://localhost:8000/.

## Deploy

Push to the `main` branch of the GitHub repo `Zachary-YS/zachary-ys.github.io`.
GitHub Pages (Settings → Pages → Deploy from branch `main`, folder `/`) publishes it within a minute.

To use a custom domain later: add a `CNAME` file containing the domain and point the domain's
DNS at GitHub Pages.

## TODO

- [ ] Add the ALV Hugging Face link once there is one (only arXiv / Project Page / Code are listed now).
- [ ] Confirm months of the National Scholarship (2024, month set to 10) and MCM/ICM result (set to 2026-04) in News.
- [ ] Fill in years for the Robotic Dog Competition and AI Challenge awards.

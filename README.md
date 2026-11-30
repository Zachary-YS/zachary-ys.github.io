# zachary-ys.github.io

Personal academic homepage of Yingsheng Zhang (张颖盛). Plain HTML + CSS, no build step.

Live at: https://zachary-ys.github.io/

## Structure

```
index.html        the whole site (profile, news, publications, experience, honors)
stylesheet.css    styles; colors live in the :root block at the top
images/           photo.jpg, paper thumbnails (230x150 box, object-fit: cover), alv.svg placeholder, favicon.svg
files/            cv_yingsheng_zhang.pdf
.nojekyll         tells GitHub Pages to serve files as-is
```

## Editing

- Add a news item: copy one `<li>` inside `<ul class="news">`, newest first.
- Add a paper: copy one `<div class="pub">` block. Thumbnail goes in `images/`, any aspect ratio works.
  To use a looping video instead of an image, replace the `<img>` with
  `<video autoplay loop muted playsinline><source src="images/xxx.mp4" type="video/mp4"></video>`.
- Update the CV: overwrite `files/cv_yingsheng_zhang.pdf`.
- Preview locally: `python3 -m http.server 8000` in this folder, then open http://localhost:8000/.

## Deploy

Push to the `main` branch of the GitHub repo `Zachary-YS/zachary-ys.github.io`.
GitHub Pages (Settings → Pages → Deploy from branch `main`, folder `/`) publishes it within a minute.

To use a custom domain later: add a `CNAME` file containing the domain and point the domain's
DNS at GitHub Pages.

## TODO

- [ ] Add Google Scholar link (commented out in the profile `links` block).
- [ ] Replace `images/alv.svg` with the real ALV teaser once public; add arXiv / project links.
- [ ] Confirm months of the National Scholarship (set to 2026-10) and MCM/ICM result (set to 2026-04) in News.
- [ ] Fill in years for the Robotic Dog Competition and AI Challenge awards.
- [ ] Decide whether to enable the "applying for PhD" line (commented out in the profile).

# SLAM Handbook Companion

An unofficial, chapter-by-chapter companion to the *SLAM Handbook: From
Localization and Mapping to Spatial Intelligence* — one short podcast episode
per chapter (all 18 chapters), an interactive demo you can manipulate for
every chapter, and coding labs. Created by Islam A. Ali. The hosts, Za3bola
and Alex, are AI voices.

Za3bola — Egyptian slang, roughly 'the playful troublemaker'.

Live site (once GitHub Pages is enabled): https://islamaali.github.io/the_slam_handbook_companion/

Podcast RSS: https://muse.ai/podcasts/feed/1308274695708315/c4d5b5ff-94fa-4d46-865f-79581ef64def

This companion is unofficial and is not affiliated with or endorsed by the
handbook's editors, authors, or publisher. Start with the source:
https://asrl.utias.utoronto.ca/~tdb/slam

## Deploy (GitHub Pages)

This repo is plain static HTML/CSS/JS — no build step.

1. Push this folder's contents to the `main` branch of
   `IslamAAli/the_slam_handbook_companion` (commands below).
2. On GitHub: repo **Settings → Pages → Build and deployment → Source:
   Deploy from a branch → Branch: `main`, folder: `/ (root)` → Save.**
3. After a minute the site is live at
   https://islamaali.github.io/the_slam_handbook_companion/

Push commands (from inside this folder, after unzipping):

```bash
git init -b main
git add .
git commit -m "SLAM Handbook Companion: complete 18-chapter site, self-hosted audio, labs"
git remote add origin https://github.com/IslamAAli/the_slam_handbook_companion.git
git push -u origin main
```

(If the repo already has commits, e.g. a README from creation, run
`git pull --rebase origin main` before pushing, or force-push only if you
are sure nothing in the repo needs keeping.)

## Custom domain (later, optional)

1. Buy/choose a domain, e.g. `slamcompanion.example.com` (subdomain, easiest)
   or an apex domain.
2. Add a file named `CNAME` at the repo root containing only the domain,
   e.g. `slamcompanion.example.com`, and push.
3. DNS at your registrar:
   - Subdomain: `CNAME` record → `islamaali.github.io`
   - Apex: four `A` records → `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153` (and optionally `AAAA` records
     `2606:50c0:8000::153`, `2606:50c0:8001::153`, `2606:50c0:8002::153`,
     `2606:50c0:8003::153`).
4. GitHub **Settings → Pages → Custom domain**: enter the domain, wait for
   the DNS check, then tick **Enforce HTTPS**.
5. Update the `og:image` / `twitter:image` absolute URLs in `index.html`
   to the new domain.

## Structure

- `index.html` — the whole site: 18 chapter boxes (3 per row), click a box
  to show that chapter's player, notes, and interactive demo. Relative URLs
  only, so it works under the `/the_slam_handbook_companion/` subpath and
  from `file://`.
- `assets/ep1.mp3` … `assets/ep18.mp3` — self-hosted episode audio
  (64 kbps mono, ~78 MB total), plus `assets/cover.webp`.
- `labs/factor-graphs/` — Chapter 1 coding lab: `factor_graph_lab.py`,
  `factor_graph_lab.ipynb` (Colab-ready), README with Colab badge, and
  verified output plots in `outputs/`.
- `.nojekyll` — tells GitHub Pages to serve files as-is.

The Colab badge already points at
`IslamAAli/the_slam_handbook_companion` (branch `main`,
`labs/factor-graphs/factor_graph_lab.ipynb`); if the repo is ever renamed,
update the badge URL in `labs/factor-graphs/README.md` and the Colab link
in `index.html`.

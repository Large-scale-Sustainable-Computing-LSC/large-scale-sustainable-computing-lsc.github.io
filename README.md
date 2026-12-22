# LSC Lab (Large-Scale Sustainable Computing) website

The lab website, built with [Hugo](https://gohugo.io) and published with GitHub Pages. It uses no third-party theme: all layouts are in `layouts/` and all styles in `assets/css/main.css`.

## Publish it on GitHub (one-time setup)

1. Create a repository on GitHub. Name it `<org>.github.io` for a root URL, or any name for `<org>.github.io/<repo>/`.
2. Push this folder:
   ```bash
   git add -A
   git commit -m "Initial site"
   git remote add origin https://github.com/<org>/<repo>.git
   git push -u origin main
   ```
3. On GitHub, open **Settings → Pages** and set **Source** to **GitHub Actions**.
4. The workflow in `.github/workflows/hugo.yml` builds and deploys on every push to `main`. Watch it under the **Actions** tab. The site URL appears there when it finishes.

### Custom domain: lsclab.org
The site is served at **https://lsclab.org**. `static/CNAME` already contains `lsclab.org`, so the setting survives every deploy.

1. At the domain registrar, add these DNS records:
   ```
   A      @    185.199.108.153
   A      @    185.199.109.153
   A      @    185.199.110.153
   A      @    185.199.111.153
   AAAA   @    2606:50c0:8000::153
   AAAA   @    2606:50c0:8001::153
   AAAA   @    2606:50c0:8002::153
   AAAA   @    2606:50c0:8003::153
   CNAME  www  large-scale-sustainable-computing-lsc.github.io.
   ```
2. On GitHub, open the repo's **Settings → Pages**, enter `lsclab.org` as the custom domain, and tick **Enforce HTTPS** once the certificate is ready (this can take up to an hour).
3. Under the org's **Settings → Pages → Verified domains**, verify `lsclab.org` so no one else can use it on GitHub.

## Preview locally

Install Hugo **extended** (`brew install hugo` on macOS), then:
```bash
hugo server
```
Open http://localhost:1313. The page reloads when you save a file.

## Editing content

| What | Where |
|---|---|
| Lab name, tagline, address, menu | `hugo.toml` |
| Home page intro text | `content/_index.md` |
| Research themes | `content/research/*.md` (one file per theme, ordered by `weight`; list key papers by id under `papers:`) |
| Projects | `content/projects/*.md` (`status: "completed"` moves a project to the Completed list) |
| People | `content/people/*.md`, photos in `static/images/people/` (square, about 640px) |
| Publications | `data/publications.yaml` |
| Software | `data/software.yaml` |
| Completed theses (shown on Join us; UvA students are also listed as alumni on People) | `data/theses.yaml` |
| Photo gallery | `content/gallery/` (see below) |
| News | `content/news/*.md` |
| Join us, Contact | `content/join.md`, `content/contact.md` |
| Colours and fonts | top of `assets/css/main.css` (keep in sync with `brand/README.md`) |
| Logo files for slides, posters, documents | `brand/` (see `brand/README.md`) |

Add new pages from templates:
```bash
hugo new content people/jane-doe.md
hugo new content news/2026-11-01-paper-accepted.md
```

People are grouped by the `group` field: `Lab lead`, `Postdocs`, `PhD students`, `Research assistants`, `MSc students`, `Alumni`. Without a `photo`, initials are shown. For a co-supervised student, set `cosupervisor`, e.g. `cosupervisor: "Prof. Jane Doe"`.

Each person's page lists their papers automatically. This works by matching author names against the person's `title`. If someone publishes under another spelling, add it to `pubNames`, e.g. `pubNames: ["Paul Joe Maliakel"]`.

### Adding photos to the gallery

1. Copy the photos into `content/gallery/`. Full-size phone photos are fine: the site makes thumbnails and web-sized versions automatically, and the originals are not published.
2. List each photo in `content/gallery/index.md`, newest first:
   ```yaml
   photos:
     - file: "2026-05-greensys-edinburgh.jpg"
       caption: "The GreenSys workshop at EuroSys 2026 in Edinburgh."
       date: "2026-05"
   ```
   Photos are grouped by year. Ask people before posting photos of them.

### Publications and BibTeX

Each paper's BibTeX entry is generated from `data/publications.yaml`, and the whole list is also built as one `.bib` file at `/publications/lsc-lab-publications.bib` (not linked from the page). Cite keys follow the pattern `surname` + `year` + first title word (e.g. `lei2026arkv`).

When a student graduates, change their `group` to `Alumni` and update `years`.

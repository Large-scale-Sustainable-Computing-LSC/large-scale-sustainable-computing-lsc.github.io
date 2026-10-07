# Large Scale Computing Systems (LSCS) website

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

### Custom domain (optional)
Add a file `static/CNAME` containing the domain (e.g. `lscs.example.org`), set the same domain under **Settings → Pages**, and ask whoever manages the domain's DNS to add a CNAME record pointing to `<org>.github.io`.

## Preview locally

Install Hugo **extended** (`brew install hugo` on macOS), then:
```bash
hugo server
```
Open http://localhost:1313. The page reloads when you save a file.

## Editing content

| What | Where |
|---|---|
| Lab name, tagline, email, address, menu | `hugo.toml` |
| Home page intro text | `content/_index.md` |
| Research themes | `content/research/*.md` (one file per theme, ordered by `weight`) |
| Projects | `content/projects/*.md` |
| People | `content/people/*.md`, photos in `static/images/people/` |
| Publications | `data/publications.yaml` |
| News | `content/news/*.md` |
| Join us, Contact | `content/join.md`, `content/contact.md` |
| Colours and fonts | top of `assets/css/main.css` |

Add new pages from templates:
```bash
hugo new content people/jane-doe.md
hugo new content news/2026-11-01-paper-accepted.md
```

People are grouped by the `group` field: `Lab lead`, `Postdocs`, `PhD students`, `Research assistants`, `MSc students`, `Alumni`. Without a `photo`, initials are shown.

Lines marked `TODO` and the example people, papers and news item are placeholders to replace.

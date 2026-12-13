# The Intelligence Lab — Yuvraj Singh

Version 2 — an interactive, static-first professional portfolio. No standalone personal portrait is included. Obsidian × Acid Green, custom mathematical 3D neural network projection, editorial case studies and a browser-local technical lab.

## Start here

Extract the ZIP. Open `index.html` in Chrome or Edge, or serve this directory locally:

```bash
python -m http.server 8080
```

On Windows, use `py -m http.server 8080` if `python` is not recognized. Open `http://localhost:8080`. No npm install, build, API keys, backend, or paid dependencies are required. The separate standalone preview file is for offline review; use the ZIP for deployment.

## Free deployment: GitHub Pages (recommended)

1. Review the supplied PDFs and certificate previews for personal information before making anything public. The original resumes include phone/email and conflicting education/date fields. Replace them with approved public versions if needed.
2. Sign in at https://github.com/whyuwe and create a **new public repository** named `portfolio`. Do not make your private project repositories public.
3. Upload the **contents** of this extracted folder (not the ZIP itself). `index.html` must be at the root, next to `style.css` and `app.js`. Preserve the `assets/` and `projects/` directories. The hidden `.nojekyll` file is included; using Git is easiest.
4. Commit the files to `main`. Open repository Settings → Pages → Build and deployment → Source: Deploy from a branch → `main` → `/ (root)` → Save.
5. Once GitHub reports a successful deployment, open its displayed URL. For this example repo name, the expected address is `https://whyuwe.github.io/portfolio/` (not yet live or verified).
6. Test project case study links, screenshots, all resume downloads, mobile menu, keyboard navigation and email draft. Check the browser console. Share the verified URL on LinkedIn and your resume.

GitHub's official guide: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

### Git commands (optional)

Run from the extracted folder in PowerShell or VS Code terminal after creating an empty GitHub repo:

```bash
git init
git add .
git commit -m "Launch Intelligence Lab portfolio"
git branch -M main
git remote add origin https://github.com/whyuwe/portfolio.git
git push -u origin main
```

Authenticate using GitHub's supported sign-in flow; never put passwords or tokens into files or chat. If repository already contains a commit, clone it first and copy the website files into that clone.

### Alternatives

- **Cloudflare Pages**: Create a Pages project, connect the portfolio repo or use Direct Upload of the extracted folder. Choose no framework, no build command (or `exit 0` where required), output directory `.`. Cloudflare currently recommends Workers Static Assets for new static sites; follow its current official setup guide: https://developers.cloudflare.com/pages/framework-guides/deploy-anything/ .
- Vercel or Netlify can also serve the static files; select a static/no-framework configuration with the repository root as the publish directory. Check plan eligibility, limits and dashboard instructions before using either. No specific account or host has been provisioned.

## Maintenance

- `index.html`: headings, experience, project summaries, certification and contact content.
- `style.css`: all design tokens, responsive layout and CSS visuals.
- `content.js`: skills and search/command metadata.
- `app.js`: 3D canvas, interactions, filters, dialogs, terminal, demos, email draft.
- `projects/*.html`: individually addressable project case studies.
- `assets/`: optimized images and two supplied resume PDFs.
- `TEST-REPORT.md`: actual verification results.


For project updates, add or edit the case HTML, the matching project article in `index.html`, and its entry in `content.js`. Replace screenshots in `assets/`, preserve meaningful alt text, and test links. Commit and push to `main` to update GitHub Pages. Avoid uploading private code, raw data or client identities.

### Troubleshooting

- Blank page/404: ensure `index.html` is in the published root and all asset folders exist.
- Missing images: check filename case and relative paths; keep directory structure intact.
- Email form: uses `mailto:` and requires a configured local email application; it does not send or store messages.
- Custom domain: optional; follow the host's DNS/HTTPS setup. Domain registration is generally not free.
- Private project evidence: provide a sanitized ZIP or README; do not expose credentials or make the repository public. A GitHub integration with scoped read access may be used for a later review.

## Version 2

The skills directory includes self-contained SVG technology symbols, grouped methods and explicit fine-tuning knowledge. Work metrics appear in the professional journey and relevant case studies. Case studies include contribution cards, architecture stages, metrics and section navigation. Review the public resumes before publishing.

## Version 3
Removed the ML Engineering résumé and its PDF, Supabase skill and project technology labels, and decorative hero figure/date labels. Two résumé options remain: Data Science & AI and Product & Data Analytics. Actual employment and education dates are unchanged.

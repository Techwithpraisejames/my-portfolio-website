# Praise James portfolio and client-acquisition site

A developer advocate, technical writer, and AI engineer's portfolio: positioning,
proof, services, case studies, speaking, and a single conversion path to `/contact`.
Statically generated, with no client-side framework.

## Tech stack

- **Site:** Python-generated static HTML served from Vercel's CDN
- **Contact form:** Small Flask serverless function using Resend

## Project structure

```
api/
  contact.py        Serverless contact-form endpoint
  theme.py          Design system: tokens + the full stylesheet
  seo.py            Per-page metadata, canonical/OG/Twitter tags, JSON-LD builders
  shell.py          Full-document shell (head, nav, main, footer)
  components.py     Shared render helpers (nav, footer, cards, CTAs, breadcrumbs)
  content.py        The content model. Edit this to add work, case studies, etc.
  pages_*.py        One module per page group (home, work, services, about, insights, contact)
  photo_data.py     Base-64 profile photo (served by /media/praise.jpg and /og.jpg)
build_static.py     Generates the public pages, sitemap, robots file, and media
requirements.txt
vercel.json         Builds the static site and configures the contact function
```

## Routes

`/` · `/work` · `/work/case-studies` · `/work/case-studies/<slug>` · `/services` ·
`/services/<slug>` · `/about` · `/insights` · `/contact` · `/sitemap.xml` · `/robots.txt`

## Editing content

Everything editable lives in `api/content.py`; no component code needs to change.
Placeholders are written as `[ADD ...]` and render as clearly marked dashed blocks.
Never replace a placeholder with an unverified client, metric, testimonial, or quote.

To change the canonical domain, edit `SITE_URL` in `api/seo.py`.

## Local development

```bash
pip install -r requirements.txt
python build_static.py
python -m http.server 5000 --directory public
```

## Contact form delivery

The contact form sends inquiries through Resend. Configure these server-side environment variables in Vercel:

- `RESEND_API_KEY`: API key from the Vercel Resend integration.
- `RESEND_FROM_EMAIL`: verified sender, for example `Portfolio <hello@yourdomain.com>`.

The recipient is set by `CONTACT_EMAIL` in `api/content.py`. The Email directly link remains available as a fallback.

## Links

- [YouTube](https://www.youtube.com/channel/UCwVDq2mG2FuNCRzAf-ypLvg)
- [Newsletter (Tech & Storytelling)](https://techwithpraisejames.substack.com/)
- [LinkedIn](https://www.linkedin.com/in/praise-james-608b91284)
- [Medium](https://medium.com/@techwithpraisejames)

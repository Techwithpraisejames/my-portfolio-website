"""Render the portfolio to static HTML for Vercel's CDN."""
from __future__ import annotations

import base64
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
API_DIR = ROOT / "api"
OUTPUT_DIR = ROOT / "public"
sys.path.insert(0, str(API_DIR))

import pages_about  # noqa: E402
import pages_contact  # noqa: E402
import pages_home  # noqa: E402
import pages_insights  # noqa: E402
import pages_services  # noqa: E402
import pages_work  # noqa: E402
from content import CASE_STUDIES, SERVICES  # noqa: E402
from photo_data import HERO_PHOTO_DATA_URI  # noqa: E402
from seo import PageMeta, SITE_URL  # noqa: E402
from shell import render_page  # noqa: E402


def output_path(route: str) -> Path:
    if route == "/":
        return OUTPUT_DIR / "index.html"
    return OUTPUT_DIR / f"{route.strip('/')}.html"


def write_page(route: str, markup: str) -> None:
    destination = output_path(route)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(markup, encoding="utf-8")


def not_found_page() -> str:
    body = """
<section class="section"><div class="container stack">
  <span class="eyebrow">404</span>
  <h1>This page moved or never existed.</h1>
  <p class="lede">Try the <a href="/work">work</a>, the <a href="/services">services</a>, or
  <a href="/contact">get in touch</a>.</p>
</div></section>
"""
    return render_page(
        PageMeta(
            title="Page not found | Praise James",
            description="This page could not be found.",
            path="/404",
        ),
        body,
        path="/404",
    )


def write_infrastructure(routes: list[str]) -> None:
    (OUTPUT_DIR / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n",
        encoding="utf-8",
    )
    urls = "".join(
        f"<url><loc>{SITE_URL}{route}</loc><changefreq>monthly</changefreq></url>"
        for route in routes
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"{urls}</urlset>"
    )
    (OUTPUT_DIR / "sitemap.xml").write_text(sitemap, encoding="utf-8")


def copy_media() -> None:
    media_dir = OUTPUT_DIR / "media"
    shutil.copytree(ROOT / "static", media_dir)
    shutil.copy2(media_dir / "praiseface-320.jpg", media_dir / "praise-320.jpg")
    shutil.copy2(media_dir / "praiseface-720.jpg", media_dir / "praise-720.jpg")
    hero_bytes = base64.b64decode(HERO_PHOTO_DATA_URI.split(",", 1)[1])
    (media_dir / "praise.jpg").write_bytes(hero_bytes)
    (OUTPUT_DIR / "og.jpg").write_bytes(hero_bytes)


def build() -> None:
    if OUTPUT_DIR.exists():
        shutil.rmtree(OUTPUT_DIR)
    OUTPUT_DIR.mkdir()

    pages = {
        "/": pages_home.render(),
        "/work": pages_work.index(),
        "/work/case-studies": pages_work.case_studies_index(),
        "/services": pages_services.overview(),
        "/about": pages_about.render(),
        "/insights": pages_insights.render(),
        "/contact": pages_contact.render(),
    }
    for service in SERVICES:
        route = f"/services/{service['slug']}"
        pages[route] = pages_services.detail(service["slug"])
    for case_study in CASE_STUDIES:
        if case_study.get("placeholder"):
            continue
        route = f"/work/case-studies/{case_study['slug']}"
        pages[route] = pages_work.case_study(case_study["slug"])

    for route, markup in pages.items():
        if markup is None:
            raise RuntimeError(f"No page was rendered for {route}")
        write_page(route, markup)

    write_page("/404", not_found_page())
    write_infrastructure(list(pages))
    copy_media()
    print(f"Built {len(pages)} pages in {OUTPUT_DIR}")


if __name__ == "__main__":
    build()

"""Build the same portfolio for GitHub Pages' repository subpath."""
from __future__ import annotations

import argparse
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit

import build_static
from content import CONTACT_EMAIL
from pages_contact import FORM_SCRIPT


EMAIL_SCRIPT = """
<script>
(function(){
  const form = document.getElementById('project-form');
  const note = document.getElementById('form-note');
  form.addEventListener('submit', function(event){
    event.preventDefault();
    if (!form.reportValidity()) return;
    if (form.elements.website_check.value) return;
    const data = new FormData(form);
    const labels = {name:'Name',email:'Email',company:'Company',website:'Website',
      need:'Project type',details:'Project details',timeline:'Timeline',budget:'Budget'};
    const body = Object.entries(labels).map(([key,label]) =>
      label + ': ' + (data.get(key) || '')).join('\\n\\n');
    note.textContent = 'Your email app will open with your project details. Review and send the draft to complete your inquiry.';
    note.hidden = false;
    window.location.href = 'mailto:EMAIL_ADDRESS?subject=' +
      encodeURIComponent('Portfolio project inquiry') + '&body=' + encodeURIComponent(body);
  });
})();
</script>
""".replace('EMAIL_ADDRESS', CONTACT_EMAIL)


def contact_fallback(markup: str) -> str:
    if FORM_SCRIPT not in markup:
        raise RuntimeError('Contact form script was not found')
    return (markup.replace(FORM_SCRIPT, EMAIL_SCRIPT)
            .replace(' novalidate>', '>')
            .replace('Send project details &rarr;', 'Open email draft &rarr;')
            .replace('Share the project, audience, and timeline. I\'ll reply with the next steps.',
                     'Share the project, audience, and timeline. This form prepares an email draft for you to send. I\'ll reply with the next steps.'))


def rewrite(markup: str, routes: set[str], prefix: str, site_url: str) -> str:
    def local_url(url: str) -> str:
        if not url.startswith('/') or url.startswith('//'):
            return url
        path = urlsplit(url).path
        if path in routes and path != '/':
            url = path + '/' + url[len(path):]
        return prefix + url

    markup = markup.replace('<script defer src="/_vercel/insights/script.js"></script>', '')
    markup = re.sub(r'\b(href|src|poster|action)="([^"]*)"',
                    lambda m: f'{m[1]}="{local_url(m[2])}"', markup)

    def srcset(match: re.Match) -> str:
        # The templates use URL + width descriptors for responsive photos.
        candidates = [candidate.strip().split(maxsplit=1) for candidate in match[1].split(',')]
        return 'srcset="' + ', '.join(' '.join([local_url(parts[0]), *parts[1:]])
                                       for parts in candidates if parts) + '"'

    markup = re.sub(r'\bsrcset="([^\"]*)"', srcset, markup)
    # Preserve primary-site canonicals to avoid competing search results.
    # Sharing cards must use a photo available on the backup host itself.
    markup = markup.replace(f'{build_static.SITE_URL}/og.jpg', f'{site_url}/og.jpg')
    return markup


class LinkCheck(HTMLParser):
    def __init__(self, prefix: str):
        super().__init__()
        self.prefix = prefix
        self.errors: list[str] = []

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if not value:
                continue
            urls = ([value] if key in {'href', 'src', 'poster', 'action'} else
                    [item.strip().split()[0] for item in value.split(',') if item.strip()]
                    if key == 'srcset' else [])
            for url in urls:
                if not url.startswith('/') or url.startswith('//'):
                    continue
                path = urlsplit(url).path
                if not path.startswith(self.prefix + '/'):
                    self.errors.append(f'Incorrect base path: {url}')
                    continue
                target = build_static.OUTPUT_DIR / path[len(self.prefix):].lstrip('/')
                if target.is_dir():
                    target /= 'index.html'
                if not target.is_file():
                    self.errors.append(f'Missing target: {url}')


def build(prefix: str, site_url: str) -> None:
    build_static.build()
    output = build_static.OUTPUT_DIR
    html_files = sorted(output.rglob('*.html'))
    routes = {'/'} | {'/' + file.relative_to(output).with_suffix('').as_posix()
                      for file in html_files if file.name not in {'index.html', '404.html'}}

    for file in html_files:
        route = '/' + file.relative_to(output).with_suffix('').as_posix()
        markup = file.read_text(encoding='utf-8')
        if route == '/contact':
            markup = contact_fallback(markup)
        markup = rewrite(markup, routes, prefix, site_url)
        if file.name not in {'index.html', '404.html'}:
            destination = file.with_suffix('') / 'index.html'
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(markup, encoding='utf-8')
            file.unlink()
        else:
            file.write_text(markup, encoding='utf-8')

    (output / '.nojekyll').touch()
    for file in output.rglob('*.html'):
        checker = LinkCheck(prefix)
        checker.feed(file.read_text(encoding='utf-8'))
        if checker.errors:
            raise RuntimeError(f'{file}: {checker.errors}')
    print(f'Validated {len(html_files)} HTML files and all local asset/navigation links for {site_url}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-path', default='/my-portfolio-website')
    parser.add_argument('--site-url', default='https://techwithpraisejames.github.io/my-portfolio-website')
    args = parser.parse_args()
    build(args.base_path.rstrip('/'), args.site_url.rstrip('/'))

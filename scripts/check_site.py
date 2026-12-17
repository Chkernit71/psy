"""Check routes, metadata, paired languages, structured data and sitemap dates."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
from collections import Counter
from datetime import date
import json
import xml.etree.ElementTree as ET
from translations_ar import AR_ROUTES
from guide_content import GUIDE_SLUG, GUIDE_TITLE, NIMH, APA

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://afafloudini.com'
REVERSE_AR = {ar: fr for fr, ar in AR_ROUTES.items()}
ERROR_PAGES = {'404.html', 'ar-404.html'}


def public_url(filename):
    return BASE + ('/' if filename == 'index.html' else '/' + filename)


class Document(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links = []; self.ids = []; self.h1 = 0; self.canonical = []
        self.og = {}; self.json_blocks = []; self.in_json = False; self.buffer = ''
        self.noindex = False; self.description = ''; self.title = ''; self.in_title = False
        self.language = ''; self.direction = ''; self.alternates = {}
        self.in_body = False; self.body_links = []; self.switch = {}
        self.main = False; self.main_tags = Counter(); self.main_images = []
        self.text = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html': self.language = a.get('lang', ''); self.direction = a.get('dir', 'ltr')
        if tag == 'body': self.in_body = True
        if tag == 'main': self.main = True
        if self.main:
            self.main_tags[tag] += 1
            if tag == 'img': self.main_images.append(a['src'])
        if 'id' in a: self.ids.append(a['id'])
        if tag == 'h1': self.h1 += 1
        for key in ('href', 'src'):
            if key in a: self.links.append(a[key])
        if tag == 'img': assert 'alt' in a and a.get('width') and a.get('height'), a
        if tag == 'iframe': assert a.get('title'), a
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a['href'])
        if tag == 'link' and a.get('rel') == 'alternate' and a.get('hreflang'):
            assert a['hreflang'] not in self.alternates, 'duplicate hreflang'
            self.alternates[a['hreflang']] = a['href']
        if tag == 'meta' and a.get('property', '').startswith('og:'): self.og[a['property']] = a['content']
        if tag == 'meta' and a.get('name') == 'robots': self.noindex = 'noindex' in a.get('content', '')
        if tag == 'meta' and a.get('name') == 'description': self.description = a.get('content', '')
        if tag == 'title': self.in_title = True
        if tag == 'script' and a.get('type') == 'application/ld+json': self.in_json = True; self.buffer = ''
        if self.in_body and tag == 'a':
            if a.get('data-language'): self.switch[a['data-language']] = a
            else: self.body_links.append(a['href'])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_data(self, data):
        if self.in_json: self.buffer += data
        if self.in_title: self.title += data
        if self.in_body: self.text.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self.in_json: self.json_blocks.append(json.loads(self.buffer)); self.in_json = False
        if tag == 'title': self.in_title = False
        if tag == 'body': self.in_body = False
        if tag == 'main': self.main = False


def check_references(value, entities, filename):
    if isinstance(value, dict):
        if set(value) == {'@id'}: assert value['@id'] in entities, (filename, 'unresolved schema reference', value)
        for child in value.values(): check_references(child, entities, filename)
    elif isinstance(value, list):
        for child in value: check_references(child, entities, filename)


pages = {p.name: Document(p.read_text()) for p in ROOT.glob('*.html')}
assert set(pages) == set(AR_ROUTES) | set(REVERSE_AR), 'Every French page must have exactly one Arabic counterpart'
for name, page in pages.items():
    source = REVERSE_AR.get(name, name)
    language = 'ar' if name in REVERSE_AR else 'fr'
    expected = public_url(name)
    assert page.h1 == 1 and len(page.ids) == len(set(page.ids)), (name, 'headings/IDs')
    assert page.title and page.description and page.json_blocks, (name, 'missing metadata/schema')
    assert page.og['og:url'] == expected, name
    assert page.noindex == (name in ERROR_PAGES), (name, 'indexing policy')
    assert not page.canonical if name in ERROR_PAGES else page.canonical == [expected], name
    assert page.language == language and page.direction == ('rtl' if language == 'ar' else 'ltr'), name
    alternates = {'fr': public_url(source), 'ar': public_url(AR_ROUTES[source]), 'x-default': public_url(source)}
    assert page.alternates == ({} if name in ERROR_PAGES else alternates), (name, 'hreflang')
    assert set(page.switch) == {'fr', 'ar'}, (name, 'missing language toggle')
    for lang, link in page.switch.items():
        target = source if lang == 'fr' else AR_ROUTES[source]
        assert link['href'] == ('/' if target == 'index.html' else '/' + target), (name, 'wrong counterpart')
        assert (link.get('aria-current') == 'page') == (lang == language), (name, 'wrong active language')
        assert link['hreflang'] == lang and link['lang'] == lang, name
    for link in page.body_links:
        parsed = urlsplit(link)
        if not parsed.scheme and parsed.path.startswith('/'):
            target = parsed.path.lstrip('/') or 'index.html'
            if target in pages:
                assert (target in REVERSE_AR) == (language == 'ar'), (name, 'internal link changes language', link)
    assert '(بالفرنسية)' not in ''.join(page.text), (name, 'unnecessary French-only label')
    graph = page.json_blocks[0]['@graph']
    entities = {node['@id']: node for node in graph}
    assert len(entities) == len(graph), (name, 'duplicate entity IDs')
    assert all(node['@type'] != 'ProfessionalService' for node in graph), name
    cabinet = entities[BASE + '/#cabinet']
    assert cabinet['@type'] == 'LocalBusiness' and cabinet['address']['addressCountry'] == 'MA', name
    assert cabinet['logo'] == BASE + '/images/logo_afaf_loudini.png', name
    assert entities[BASE + '/#afaf-loudini']['worksFor'] == {'@id': cabinet['@id']}, name
    assert entities[expected]['isPartOf'] == {'@id': BASE + '/#website'}, name
    assert entities[expected]['inLanguage'] == language, name
    check_references(graph, entities, name)
    if source == 'localisation.html': assert entities[expected]['@type'] == 'ContactPage'
    if source == 'afaf-loudini.html': assert entities[expected]['mainEntity'] == {'@id': BASE + '/#afaf-loudini'}
    if source == GUIDE_SLUG:
        article = entities[expected + '#article']
        assert article['@type'] == 'Article' and article['headline'] == page.title
        assert article['publisher'] == {'@id': cabinet['@id']}
        assert article['mainEntityOfPage'] == {'@id': expected}
        assert entities[expected]['mainEntity'] == {'@id': article['@id']}
        assert 'author' not in article and 'reviewedBy' not in article, 'Do not imply practitioner authorship or review'
        assert article['citation'] == [NIMH, APA]
        assert NIMH in page.body_links and APA in page.body_links
        assert page.og['og:type'] == 'article'
        assert {'demande', 'formation', 'questions', 'pratique', 'premier-rendez-vous', 'cabinet', 'sources'} <= set(page.ids)
        if language == 'fr': assert page.title == GUIDE_TITLE
    if source == 'departments.html':
        services = [node for node in graph if node['@type'] == 'Service']
        assert len(services) == 6 and len(entities[expected]['mainEntity']) == 6
        assert {urlsplit(node['url']).fragment for node in services} <= set(page.ids)
        assert all(urlsplit(node['url']).path == urlsplit(expected).path for node in services)
        assert {'enfant', 'adolescent'} <= set(page.ids)
    for link in page.links:
        url = urlsplit(link)
        if url.scheme and url.scheme not in ('http', 'https'): continue
        if url.netloc and url.netloc != 'afafloudini.com': continue
        target = unquote(url.path).lstrip('/') or (name if not url.path else 'index.html')
        assert (ROOT / target).is_file(), (name, link, 'missing file')
        if url.fragment and target in pages: assert url.fragment in pages[target].ids, (name, link, 'missing anchor')

for fr, ar in AR_ROUTES.items():
    assert pages[fr].ids == pages[ar].ids, (fr, 'section anchors differ')
    assert pages[fr].main_tags == pages[ar].main_tags, (fr, 'translated page layout differs')
    assert pages[fr].main_images == pages[ar].main_images, (fr, 'translated page images differ')

for source in ('index.html', 'articles.html'):
    assert '/' + GUIDE_SLUG in pages[source].body_links, (source, 'guide must be discoverable')
    assert '/' + AR_ROUTES[GUIDE_SLUG] in pages[AR_ROUTES[source]].body_links

sitemap_root = ET.parse(ROOT / 'sitemap.xml').getroot()
sitemap = [entry.find('{*}loc').text for entry in sitemap_root]
assert set(sitemap) == {public_url(name) for name in pages if name not in ERROR_PAGES}
assert len(sitemap) == len(set(sitemap)), 'duplicate sitemap URLs'
for entry in sitemap_root:
    url = entry.find('{*}loc').text
    modified = entry.find('{*}lastmod').text
    date.fromisoformat(modified)
    filename = urlsplit(url).path.lstrip('/') or 'index.html'
    graph = pages[filename].json_blocks[0]['@graph']
    assert next(node for node in graph if node['@id'] == url)['dateModified'] == modified, (url, 'date mismatch')
assert len({page.title for page in pages.values()}) == len(pages), 'duplicate page titles'
assert len({page.description for page in pages.values()}) == len(pages), 'duplicate descriptions'
assert (ROOT / 'CNAME').read_text().strip() == 'afafloudini.com'
assert 'Sitemap: ' + BASE + '/sitemap.xml' in (ROOT / 'robots.txt').read_text()
print(f'PASS: {len(pages)} pages / {len(AR_ROUTES)} FR–AR pairs; layout parity, language switches, localized links, hreflang, metadata, schema, assets, anchors and sitemap.')

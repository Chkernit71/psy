"""Check local routes, assets, fragments, metadata, and structured data."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
import json
from datetime import date
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parent.parent
BASE='https://afafloudini.com'
class Document(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.links=[]; self.ids=[]; self.h1=0; self.canonical=[]; self.og={}; self.json_blocks=[]; self.in_json=False; self.buffer=''; self.noindex=False; self.description=''; self.title=''; self.in_title=False; self.language=''; self.direction=''; self.alternates={}
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='html': self.language=a.get('lang',''); self.direction=a.get('dir','ltr')
        if 'id' in a: self.ids.append(a['id'])
        if tag=='h1': self.h1+=1
        for key in ('href','src'):
            if key in a: self.links.append(a[key])
        if tag=='img': assert 'alt' in a and a.get('width') and a.get('height'),a
        if tag=='iframe': assert a.get('title'),a
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a['href'])
        if tag=='link' and a.get('rel')=='alternate' and a.get('hreflang'):
            assert a['hreflang'] not in self.alternates,'duplicate hreflang'
            self.alternates[a['hreflang']]=a['href']
        if tag=='meta' and a.get('property','').startswith('og:'): self.og[a['property']]=a['content']
        if tag=='meta' and a.get('name')=='robots': self.noindex='noindex' in a.get('content','')
        if tag=='meta' and a.get('name')=='description': self.description=a.get('content','')
        if tag=='title': self.in_title=True
        if tag=='script' and a.get('type')=='application/ld+json': self.in_json=True; self.buffer=''
    def handle_data(self,data):
        if self.in_json: self.buffer+=data
        if self.in_title: self.title+=data
    def handle_endtag(self,tag):
        if tag=='script' and self.in_json: self.json_blocks.append(json.loads(self.buffer)); self.in_json=False
        if tag=='title': self.in_title=False
pages={p.name:Document(p.read_text()) for p in ROOT.glob('*.html')}
for name,page in pages.items():
    assert page.h1==1,(name,'one h1 required')
    assert len(page.ids)==len(set(page.ids)),(name,'duplicate ids')
    assert page.json_blocks,(name,'missing structured data')
    expected=BASE+('/' if name=='index.html' else '/'+name)
    assert page.og['og:url']==expected,name
    assert page.noindex if name=='404.html' else page.canonical==[expected],name
    assert page.title and page.description,(name,'missing title/description')
    assert page.noindex == (name=='404.html'),(name,'unexpected indexing policy')
    graph=page.json_blocks[0]['@graph']
    entities={node['@id']:node for node in graph}
    assert len(entities)==len(graph),(name,'duplicate structured entity IDs')
    assert all(node['@type']!='ProfessionalService' for node in graph),(name,'deprecated business type')
    cabinet=entities[BASE+'/#cabinet']
    assert cabinet['@type']=='LocalBusiness' and cabinet['address']['addressCountry']=='MA',name
    assert cabinet['logo']==BASE+'/images/logo_afaf_loudini.png',name
    assert entities[BASE+'/#afaf-loudini']['worksFor']=={'@id':cabinet['@id']},name
    assert entities[expected]['isPartOf']=={'@id':BASE+'/#website'},name
    assert entities[expected]['inLanguage']==page.language,name
    assert page.language==('ar' if name=='ar.html' else 'fr'),name
    assert page.direction==('rtl' if name=='ar.html' else 'ltr'),name
    if name in ('index.html','ar.html'):
        assert page.alternates=={'fr':BASE+'/','ar':BASE+'/ar.html','x-default':BASE+'/'},name
    else:
        assert not page.alternates,(name,'untranslated pages must not claim a translated counterpart')
    def check_references(value):
        if isinstance(value,dict):
            if set(value)=={'@id'}:
                assert value['@id'] in entities,(name,'unresolved schema reference',value)
            for child in value.values(): check_references(child)
        elif isinstance(value,list):
            for child in value: check_references(child)
    check_references(graph)
    if name=='localisation.html': assert entities[expected]['@type']=='ContactPage'
    if name=='afaf-loudini.html': assert entities[expected]['mainEntity']=={'@id':BASE+'/#afaf-loudini'}
    if name=='departments.html':
        services=[node for node in graph if node['@type']=='Service']
        assert len(services)==6 and len(entities[expected]['mainEntity'])==6
        assert {urlsplit(node['url']).fragment for node in services} <= set(page.ids)
        assert {'enfant','adolescent'} <= set(page.ids)
    for link in page.links:
        url=urlsplit(link)
        if url.scheme and url.scheme not in ('http','https'): continue
        if url.netloc and url.netloc!='afafloudini.com': continue
        target=unquote(url.path).lstrip('/') or (name if not url.path else 'index.html')
        if target=='/': target='index.html'
        assert (ROOT/target).is_file(),(name,link,'missing file')
        if url.fragment and target in pages: assert url.fragment in pages[target].ids,(name,link,'missing anchor')
sitemap=[x.text for x in ET.parse(ROOT/'sitemap.xml').getroot().findall('{*}url/{*}loc')]
assert set(sitemap)=={BASE+('/' if n=='index.html' else '/'+n) for n in pages if n!='404.html'}
assert len(sitemap)==len(set(sitemap)),'duplicate sitemap URLs'
for entry in ET.parse(ROOT/'sitemap.xml').getroot():
    url=entry.find('{*}loc').text
    modified=entry.find('{*}lastmod').text
    date.fromisoformat(modified)
    filename=urlsplit(url).path.lstrip('/') or 'index.html'
    graph=pages[filename].json_blocks[0]['@graph']
    assert next(node for node in graph if node['@id']==url)['dateModified']==modified,(url,'date mismatch')
assert len({page.title for page in pages.values()})==len(pages),'duplicate page titles'
assert len({page.description for page in pages.values()})==len(pages),'duplicate descriptions'
assert (ROOT/'CNAME').read_text().strip()=='afafloudini.com'
assert 'Sitemap: '+BASE+'/sitemap.xml' in (ROOT/'robots.txt').read_text()
print(f'PASS: {len(pages)} pages; routes/assets, metadata, languages/hreflang, indexing, linked schema entities, service anchors, sitemap dates and domain configuration.')

"""Offline checks of the currently served single-version site contract."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import hashlib,re
ROOT=Path(__file__).resolve().parents[1]
PIN='da2a63601d9a0cf65cd3e825e6bbc6b4193ef169'
HASHES={'en':'329072402a06bdfcc640a199e5c29b1a8ac024b3d40f582b736f60c86528793d','tr':'ceec78da110887ab54747754af8086a179ec1f6b25eefcf3b177a2632251c341'}
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.options=[];self.text=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  for attr in ('href','src'):
   if attr in d:self.links.append(d[attr])
  if tag=='option' and 'value' in d:self.options.append(d['value'])
 def handle_data(self,t):self.text.append(t)
def load(name):
 s=(ROOT/name).read_text();p=Page();p.feed(s);return s,p
def local_links(page):
 for link in page.links:
  u=urlsplit(link)
  if not u.scheme and not u.netloc and u.path:assert (ROOT/u.path).exists(),link
locales=set()
for lang in HASHES:
 plain=(ROOT/f'text/agreement.{lang}.txt').read_bytes()
 assert hashlib.sha256(plain).hexdigest()==HASHES[lang]
 text,p=load(lang+'.html');local_links(p)
 assert re.findall(r'<span aria-hidden="true">(\d\d)</span>',text)==[f'{n:02}' for n in range(1,11)]
 assert 'HumanAI 1.0' in text and PIN in text and HASHES[lang] in text
 assert 'Kişiselleştirilebilir Sürekli Eğitim' in text if lang=='tr' else 'Personalizable Continuous Education' in text
 assert 'bağımsız denetlenmedi' in text if lang=='tr' else 'not independently audited' in text
 assert f'decisions/NEXTETHICS-1.0-2026-12-23.{lang}.html' in p.links
 decision=(ROOT/f'decisions/NEXTETHICS-1.0-2026-12-23.{lang}.html').read_text()
 assert PIN in decision and all(h in decision for h in HASHES.values())
 assert '1/1' in decision and '13:10:38 UTC' in decision
 assert 'Onaylıyorum. İnsan merkezli hukuk konseyi olarak 1.0 onaylıyorum' in decision
 assert 'bağımsız olarak denetlenmedi' in decision if lang=='tr' else 'not independently audited' in decision
 assert 'language-current.js' in p.links and f'text/agreement.{lang}.txt' in p.links
 assert not any('1.1' in l for l in p.links),lang
 assert len(p.options)==38
 locales.update(p.options)
 for alias in [f'humanai.{lang}.html',f'agreement-1.1.{lang}.html']:
  s,a=load(alias)
  assert f'0;url={lang}.html' in s and not '<article' in s
for l in locales-{'en.html','tr.html'}:
 s,p=load(l)
 assert f'0;url=translate.html?target={Path(l).stem}' in s and '<article' not in s
for lang in HASHES:
 s,p=load(f'ethics.{lang}.html')
 local_links(p)
 assert not any('1.1' in l for l in p.links)
 assert 'HumanAI 1.0' in s and PIN in s
js=(ROOT/'language-current.js').read_text()
assert '1.1' not in js and 'canonicalLang=currentLanguage==="tr"?"tr":"en"' in js
assert 'text/agreement.en.txt' in js and PIN in js
assert 'requestedTarget' in js and 'text-based acceptance' in js
assert 'NEXTETHICS-1.0-2026-12-23.tr.html' in js and 'NEXTETHICS-1.0-2026-12-23.en.html' in js
assert '1/1' in js and 'not independently audited' in js
s,p=load('translate.html')
assert 'language-current.js' in p.links and 'translation drafts, not verified or Council-approved translations' in s
for p in (ROOT/'text').glob('agreement.*.txt'):
 if p.name not in {'agreement.en.txt','agreement.tr.txt'}:
  assert 'Git history' in p.read_text() or 'Git geçmişinde' in p.read_text()
print(f'Checked {len(locales)} locale routes, two exact canonical checksums, copy source, legacy redirects and current ethics links.')

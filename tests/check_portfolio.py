from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
root=Path(__file__).resolve().parents[1]
class Check(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=set(); self.links=[]; self.errors=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            if a['id'] in self.ids: self.errors.append('Duplicate ID: '+a['id'])
            self.ids.add(a['id'])
        if tag=='img' and not a.get('alt'): self.errors.append('Missing image alt')
        for k in ('href','src'):
            if a.get(k): self.links.append(a[k])
c=Check(); c.feed((root/'index.html').read_text(encoding='utf-8'))
for link in c.links:
    u=urlsplit(link)
    if u.scheme or u.netloc: continue
    if u.path and not (root/unquote(u.path)).exists(): c.errors.append('Missing asset: '+link)
    if not u.path and u.fragment and u.fragment not in c.ids: c.errors.append('Missing anchor: '+link)
assert not c.errors, c.errors
print('Portfolio local asset, anchor, ID and image-alt checks passed.')

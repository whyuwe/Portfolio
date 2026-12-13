from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root=Path(__file__).resolve().parent.parent
class Parser(HTMLParser):
    def __init__(self): super().__init__(); self.refs=[]; self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.add(a['id'])
        for key in ('href','src','data-image'):
            if a.get(key): self.refs.append(a[key])
parsed={}
for path in root.rglob('*.html'):
    parser=Parser();parser.feed(path.read_text(encoding='utf-8'));parsed[path.resolve()]=parser
n=0
for path,parser in parsed.items():
    for ref in parser.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc: continue
        target=(path.parent/unquote(u.path)).resolve() if u.path else path
        assert target.exists(), (path,ref)
        if u.fragment and target in parsed: assert u.fragment in parsed[target].ids, (path,ref)
        n+=1
print(f'PASS: {n} local links and assets in {len(parsed)} HTML files')

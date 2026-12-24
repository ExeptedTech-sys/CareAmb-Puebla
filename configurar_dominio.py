#!/usr/bin/env python3
"""Configura URLs absolutas, mapa del sitio y dominio de GitHub Pages. Python 3, sin dependencias."""
from pathlib import Path
import argparse, re, json, html
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('dominio',nargs='?',help='Dominio real, sin ruta, con o sin https://')
a=p.parse_args();raw=(a.dominio or input('Dominio real de CareAmb (sin ruta): ')).strip()
if '://' not in raw:raw='https://'+raw
u=urlsplit(raw)
if u.scheme!='https' or u.path not in ('','/') or u.query or u.fragment or u.port or u.username or not re.fullmatch(r'[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+',u.hostname or '') or (u.hostname or '').endswith(('.test','.invalid','.example')):p.error('Usa un dominio real con HTTPS, sin puerto ni ruta.')
base='https://'+u.hostname;root=Path(__file__).resolve().parent
old=(root/'CNAME').read_text().strip() if (root/'CNAME').exists() else ''
files=sorted(root.glob('*.html'));urls=[]
def absolute(v):
 if not isinstance(v,str):return v
 if old and v.startswith('https://'+old+'/'):return base+v[len('https://'+old):]
 if v.startswith('/') and not v.startswith('//'):return base+v
 return v
def walk(v):
 if isinstance(v,dict):return {k:walk(x) for k,x in v.items()}
 if isinstance(v,list):return [walk(x) for x in v]
 return absolute(v)
for f in files:
 t=f.read_text(encoding='utf-8');url=base+('/' if f.name=='index.html' else '/'+f.name)
 t=re.sub(r'<link\b[^>]*\brel="canonical"[^>]*/?>',f'<link href="{url}" rel="canonical"/>',t)
 def meta(m):
  tag=m.group(0)
  if 'property="og:url"' in tag:return re.sub(r'content="[^"]*"',f'content="{url}"',tag)
  if 'property="og:image"' in tag or 'name="twitter:image"' in tag:return re.sub(r'content="([^"]*)"',lambda k:'content="'+html.escape(absolute(html.unescape(k.group(1))),quote=True)+'"',tag)
  return tag
 t=re.sub(r'<meta\b[^>]*>',meta,t)
 t=re.sub(r'(<script type="application/ld\+json">)(.*?)(</script>)',lambda m:m[1]+json.dumps(walk(json.loads(m[2])),ensure_ascii=False,separators=(',',':'))+m[3],t,flags=re.S)
 f.write_text(t,encoding='utf-8')
 if f.name!='404.html' and 'noindex' not in re.search(r'<head>.*?</head>',t,re.S).group(0):urls.append(url)
ns='http://www.sitemaps.org/schemas/sitemap/0.9';ET.register_namespace('',ns);tree=ET.Element('{'+ns+'}urlset')
for url in urls:ET.SubElement(ET.SubElement(tree,'{'+ns+'}url'),'{'+ns+'}loc').text=url
ET.indent(tree);ET.ElementTree(tree).write(root/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n',encoding='utf-8');(root/'CNAME').write_text(u.hostname+'\n',encoding='utf-8')
print(f'Configurado {base}: {len(urls)} páginas indexables. Sube los archivos del sitio y configura DNS/HTTPS.')

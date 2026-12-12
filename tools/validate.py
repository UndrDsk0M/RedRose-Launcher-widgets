"""Validate catalog integrity and renderer-1 limits using only Python stdlib.

The app is the final schema validator. Run from any directory with Python 3.10+.
"""
import hashlib
import json
import math
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {'battery','activity','storage','photos','calendar','note'}
BINDINGS = {**{f'battery.{x}':'battery' for x in ('level','status')},
            **{f'storage.{x}':'storage' for x in ('free','total','used')},
            'activity.today':'activity','note.text':'note',
            'date.day':'calendar','date.label':'calendar'}

def require(condition, message):
    if not condition: raise ValueError(message)
def keys(obj, allowed):
    require(isinstance(obj,dict),'Expected object')
    require(not (set(obj)-set(allowed)),f'Unknown keys: {set(obj)-set(allowed)}')
def string(value, limit):
    require(isinstance(value,str) and 0<len(value)<=limit,'Invalid text')
    return value
def slug(value):
    require(re.fullmatch(r'[a-z][a-z0-9-]*',string(value,64)), 'Invalid ID')
def number(value, low, high):
    require(type(value) in (int,float) and math.isfinite(value) and low<=value<=high,'Number outside bounds')
def color(value):
    require(isinstance(value,str) and re.fullmatch(r'#(?:[a-fA-F0-9]{6}|[a-fA-F0-9]{8})',value),'Invalid color')
def asset(a, limit):
    keys(a,{'path','sha256'})
    p=string(a.get('path'),180)
    require(re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._/-]*',p) and all(s and not s.startswith('.') for s in p.split('/')),'Invalid path')
    require(re.fullmatch('[a-f0-9]{64}',string(a.get('sha256'),64)),'Invalid checksum')
    path=ROOT/p
    require(path.is_file(),f'Missing {p}')
    b=path.read_bytes()
    require(len(b)<=limit,f'{p} exceeds size limit')
    require(hashlib.sha256(b).hexdigest()==a['sha256'],f'Checksum mismatch: {p}')
    return path,b
def image(path, data):
    # Published previews/assets are PNGs. Reject other types here rather than
    # claiming to have verified image dimensions without a decoder.
    require(data[:8]==b'\x89PNG\r\n\x1a\n',f'PNG validation only: {path}')
    w,h=struct.unpack('>II',data[16:24])
    require(0<w<=4096 and 0<h<=4096 and w*h<=8_000_000,f'Image dimensions: {path}')

def design(d):
    keys(d,{'schemaVersion','id','sources','style','layout','assets','background'})
    require(d.get('schemaVersion')==1,'Invalid schema')
    slug(d.get('id'))
    sources=d.get('sources')
    require(isinstance(sources,list) and all(isinstance(s,str) for s in sources),'Invalid sources')
    require(len(sources)<=6 and len(set(sources))==len(sources) and set(sources)<=SOURCES,'Invalid sources')
    s=d.get('style');keys(s,{'primary','secondary','accent','fontFamily','fontWeight','padding','radius','blur','opacity'})
    for k in ('primary','secondary','accent'):
        if k in s: color(s[k])
    if 'fontFamily' in s: require(s['fontFamily'] in ('system','serif','mono'),'Invalid font')
    if 'fontWeight' in s: require(s['fontWeight'] in (300,400,500,600,700),'Invalid weight')
    for k,lo,hi in [('padding',0,28),('radius',12,36),('blur',0,24),('opacity',0,.25)]:
        if k in s: number(s[k],lo,hi)
    assets=d.get('assets',{});require(isinstance(assets,dict) and len(assets)<=4,'Too many assets')
    byte_count=0
    for aid,a in assets.items():
        slug(aid);p,b=asset(a,2*1024*1024)
        require(p.suffix in ('.png','.jpg','.jpeg','.webp'),'Invalid image extension')
        image(p,b);byte_count+=len(b)
    if 'background' in d: require(d['background'] in assets,'Missing background')
    count=0
    def node(n,depth):
        nonlocal count
        count+=1;require(count<=48 and depth<=6,'Layout complexity exceeded')
        if n.get('type')=='tool':
            keys(n,{'type','tool','variant'})
            tools = {'notepad':'note','memories':'photos','mini-calendar':'calendar','up-next':'calendar',
                     'time-between':'calendar','screen-time-today':'activity',
                     **dict.fromkeys(('checklist','counting-down','quick-timer','next-alarm','favorite-people',
                                      'saved-places','continue-reading','their-time','last-done'))}
            require(depth == 0 and n.get('tool') in tools and n.get('variant') in ('a','b','c'),'Invalid tool')
            source=tools[n['tool']]
            require(source is None or source in sources,'Missing tool source')
            return
        keys(n,{'type','children','flex','text','binding','size','weight','color','source','asset','action','align'})
        kind=n.get('type')
        require(kind in ('row','column','text','spacer','chart','ring','image'),'Invalid node')
        if 'flex' in n:
            number(n['flex'],1,8);require(n['flex']==int(n['flex']),'Invalid flex')
        if 'size' in n: number(n['size'],8,56)
        if 'weight' in n: require(n['weight'] in (300,400,500,600,700),'Invalid weight')
        if 'color' in n and n['color'] not in ('primary','secondary','accent'): color(n['color'])
        if 'align' in n: require(n['align'] in ('left','center','right'),'Invalid alignment')
        if 'text' in n: string(n['text'],160)
        if 'binding' in n: require(n['binding'] in BINDINGS and BINDINGS[n['binding']] in sources,'Invalid binding')
        if 'action' in n:
            require(n['action'] in ('refresh','photos','note','calendar'),'Invalid action')
            require(n['action']=='refresh' or n['action'] in sources,'Undeclared action source')
        if kind in ('row','column'):
            cs=n.get('children');require(isinstance(cs,list) and 1<=len(cs)<=8,'Invalid children')
            for c in cs: node(c,depth+1)
        else: require('children' not in n,'Leaf children')
        if kind=='text': require('text' in n or 'binding' in n,'Missing text')
        if kind=='chart': require(n.get('source') in ('battery','activity') and n['source'] in sources,'Invalid chart')
        if kind=='ring': require(n.get('source')=='storage' and 'storage' in sources,'Invalid ring')
        if kind=='image':
            require(not ('source' in n and 'asset' in n),'Conflicting image source')
            require(n.get('asset') in assets or (n.get('source')=='photos' and 'photos' in sources),'Invalid image')
    node(d.get('layout'),0)
    return byte_count

def main():
    raw=(ROOT/'catalog.json').read_bytes();require(len(raw)<=128*1024,'Catalog too large')
    c=json.loads(raw);keys(c,{'schemaVersion','designs'})
    require(c.get('schemaVersion')==1 and isinstance(c.get('designs'),list) and len(c['designs'])<=60,'Invalid catalog')
    ids=set()
    for e in c['designs']:
        keys(e,{'id','name','description','version','minRenderer','design','preview'})
        slug(e.get('id'));require(e['id'] not in ids,'Duplicate ID');ids.add(e['id'])
        string(e.get('name'),64);string(e.get('description'),160)
        for k,hi in [('version',1000000),('minRenderer',1000)]:
            number(e.get(k),1,hi);require(e[k]==int(e[k]),'Noninteger version')
        require(e['minRenderer'] in (1,2),'Unknown renderer')
        p,b=asset(e.get('design'),24*1024)
        require(p.suffix=='.json' and p.parent.name==e['id'],'Design path/ID mismatch')
        d=json.loads(b);require(d.get('id')==e['id'],'Design ID mismatch')
        require(e['minRenderer'] >= (2 if d['layout']['type']=='tool' else 1),'Incorrect minimum renderer')
        total=design(d)+len(b);require(total<=6*1024*1024,'Design budget exceeded')
        if 'preview' in e:
            p,b=asset(e['preview'],512*1024);image(p,b)
    print(f'PASS: {len(ids)} widget designs, schemas, IDs, bindings, actions, checksums, images and size limits.')

if __name__=='__main__': main()

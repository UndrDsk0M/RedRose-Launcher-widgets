"""Illustrative renderer-1 previews; Pillow required, no Flutter/app build.

The app remains the authoritative renderer. Values are fixed fictional samples.
"""
from pathlib import Path
import math
from PIL import Image, ImageDraw, ImageFont

SAMPLES = {'battery.level': '78%', 'battery.status': 'On battery',
           'storage.free': '42.8 GB', 'storage.total': '128.0 GB',
           'storage.used': '67%', 'activity.today': '2h 14m',
           'note.text': 'Make room for\nwhat matters today.',
           'date.day': '4', 'date.label': 'Fri, Dec 4'}

def render(design, path, width=720, height=464, empty=False):
    scale = height / 232
    style = design['style']
    im = Image.new('RGB', (width, height))
    pix = im.load()
    for y in range(height):
        for x in range(width):
            glow = max(0, 1 - math.hypot(x / width - .1, y / height - .1))
            pix[x, y] = (int(14 + 15 * glow), int(19 + 16 * glow), int(27 + 20 * glow))
    draw = ImageDraw.Draw(im)
    radius = int(style.get('radius', 28) * scale)
    draw.rounded_rectangle((1, 1, width-2, height-2), radius, outline='#56616D', width=1)
    def color(value):
        value = style.get(value, value)
        if value is None: value = style.get('primary', '#F3F3F3')
        if len(value) == 9: value = '#' + value[3:]
        return value
    def font(size, weight=400):
        family = {'mono': 'Mono', 'serif': 'Serif'}.get(style.get('fontFamily'), 'Sans')
        face = 'Bold' if weight >= 600 else 'Regular'
        return ImageFont.truetype(f'/usr/share/fonts/liberation/Liberation{family}-{face}.ttf', max(1, round(size)))
    def text(value, box, size, fill, align='left', weight=400):
        x, y, w, h = box
        lines = str(value).splitlines()[:3]
        size *= scale
        while size > 2:
            f = font(size, weight)
            widest = max(draw.textlength(line, font=f) for line in lines)
            if widest <= w and len(lines) * size * 1.2 <= h: break
            size -= 1
        lh = size * 1.2
        for i, line in enumerate(lines):
            tw = draw.textlength(line, font=f)
            tx = x + ((w - tw) / 2 if align == 'center' else w - tw if align == 'right' else 0)
            draw.text((tx, y + (h-lh*len(lines))/2 + i*lh), line, font=f, fill=fill)
    def node(n, box):
        x, y, w, h = box
        kind = n['type']
        if kind in ('row', 'column'):
            total = sum(c.get('flex', 1) for c in n['children'])
            pos = 0
            for c in n['children']:
                share = c.get('flex', 1) / total
                node(c, (x+pos*w, y, w*share, h) if kind == 'row' else (x, y+pos*h, w, h*share))
                pos += share
        elif kind == 'text':
            binding = n.get('binding')
            value = SAMPLES[binding] if binding else n.get('text', '')
            if empty and binding:
                value = {'note.text':'Tap to write a note', 'date.day':'4', 'date.label':'Fri, Dec 4'}.get(binding, '—')
            text(value, box, n.get('size', 14), color(n.get('color', 'primary')), n.get('align', 'left'), n.get('weight', style.get('fontWeight', 400)))
        elif kind == 'ring':
            d = min(w, h)-10*scale
            b = (x+(w-d)/2, y+(h-d)/2, x+(w+d)/2, y+(h+d)/2)
            draw.arc(b, 0, 360, fill='#36414C', width=round(4*scale))
            if not empty: draw.arc(b, -90, -90+360*.67, fill=color('accent'), width=round(4*scale))
            text('—' if empty else '67%', box, 26, color('primary'), 'center', 300)
        elif kind == 'chart' and not empty:
            if n['source'] == 'activity':
                values = [85, 142, 63, 156, 104, 180, 134]
                for i, v in enumerate(values):
                    step = w/7
                    bh = h*v/max(values)
                    draw.rounded_rectangle((x+i*step+step*.35, y+h-bh, x+i*step+step*.65, y+h), radius=5*scale, fill=color('accent') if i==6 else '#657682')
            else:
                values = [91, 89, 87, 85, 83, 82, 80, 78]
                points = [(x+i*w/7, y+2*scale+(1-v/100)*(h-4*scale)) for i,v in enumerate(values)]
                draw.line(points, fill=color('accent'), width=round(1.6*scale))
                px,py=points[-1]
                draw.ellipse((px-2*scale,py-2*scale,px+2*scale,py+2*scale), fill=color('accent'))
        elif kind == 'image':
            draw.rounded_rectangle((x+1,y+1,x+w-1,y+h-1),12*scale,fill='#293743')
            text('Choose photos', box, 12, color('secondary'), 'center')
    p = style.get('padding', 22)*scale
    node(design['layout'], (p,p,width-2*p,height-2*p))
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    im.save(path, optimize=True)
    return im

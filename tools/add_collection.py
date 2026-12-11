"""Generate the 42 renderer-1 collection additions and illustrative previews.

Run once against the five-entry starter catalog. Safe to rerun: existing entries
are retained and matching collection entries are replaced deterministically.
"""
import hashlib
import json
from pathlib import Path
from preview import render

ROOT = Path(__file__).resolve().parents[1]
def t(value, size=12, flex=1, color='secondary', action=None, align='left', weight=400):
    n = {'type':'text', 'binding' if '.' in value and value.split('.')[0] in ('battery','storage','activity','note','date') else 'text':value,
         'size':size, 'flex':flex, 'color':color, 'align':align, 'weight':weight}
    if action: n['action']=action
    return n
def box(kind, *children, flex=1, action=None):
    n={'type':kind,'children':list(children),'flex':flex}
    if action: n['action']=action
    return n
def row(*children, **kw): return box('row',*children,**kw)
def col(*children, **kw): return box('column',*children,**kw)
def gap(flex=1): return {'type':'spacer','flex':flex}
def chart(source, flex=4): return {'type':'chart','source':source,'flex':flex}
def ring(flex=3): return {'type':'ring','source':'storage','flex':flex}
def metric(binding, size=36, flex=3, **kw): return t(binding,size,flex,'primary',**kw)
def label(value, **kw): return t(value,**kw)

PALETTES = {
 'mint': ('#F0FFF8','#ADC9BD','#9BE8C2','system'),
 'amber': ('#FFF5E2','#D2BE9A','#F3BD69','mono'),
 'rose': ('#FFF0F2','#D8B7C0','#F5A8BB','serif'),
 'ice': ('#EDF7FF','#A8BECE','#94D4F5','system'),
 'lilac': ('#F5F0FF','#BFB2D2','#C9ADF6','serif'),
 'chalk': ('#F4F4F2','#BABAB6','#DEDFD7','mono'),
}
ITEMS=[]
def add(id, name, description, sources, layout, palette, group):
    a,b,c,font=PALETTES[palette]
    design={'schemaVersion':1,'id':id,'sources':sources,
      'style':{'primary':a,'secondary':b,'accent':c,'fontFamily':font,'fontWeight':400,
               'padding':20,'radius':24,'blur':18,'opacity':.09},'layout':layout}
    ITEMS.append((name, description, design, group))

def battery():
    add('charge-ledger','Charge Ledger','Battery percentage and charging state in a spacious two-column ledger.', ['battery'],
        row(col(label('POWER'),metric('battery.level',48,5)),gap(),col(label('STATE'),t('battery.status',16,3,'accent'),label('Tap to refresh',action='refresh'))),'amber','Battery')
    add('power-trace','Power Trace','A wide battery history line with percentage and charging state.', ['battery'],
        col(row(label('BATTERY HISTORY'),metric('battery.level',24,align='right')),chart('battery',5),label('battery.status')),'mint','Battery')
    add('battery-beacon','Battery Beacon','A centered battery reading with a clear refresh action.', ['battery'],
        col(label('CURRENT CHARGE',align='center'),metric('battery.level',56,5,align='center'),t('battery.status',14,1,'accent',align='center'),label('Refresh reading',action='refresh',align='center')),'ice','Battery')
    add('charge-sidebar','Charge Sidebar','Battery history beside a narrow column of current power readings.', ['battery'],
        row(chart('battery',5),gap(),col(label('CHARGE'),metric('battery.level',32,3),label('battery.status'),flex=3)),'rose','Battery')
    add('power-receipt','Power Receipt','A monospace power receipt with labeled status rows.', ['battery'],
        col(label('DEVICE / POWER'),row(label('Level'),metric('battery.level',30,align='right'),flex=3),row(label('State'),t('battery.status',12,1,'accent',align='right')),label('Refresh snapshot',action='refresh')),'chalk','Battery')
    add('charge-horizon','Charge Horizon','A large charge metric over a slim history trace.', ['battery'],
        col(row(metric('battery.level',52,3),t('battery.status',14,2,'accent',align='right'),flex=4),gap(),chart('battery',2),label('Recorded charge history')),'lilac','Battery')

def activity():
    add('usage-ledger','Usage Ledger','Today’s screen time paired with the recorded usage bars. Usage Access is optional.', ['activity'],
        row(col(label('SCREEN TIME'),metric('activity.today',34,4),label('Today')),gap(),chart('activity',5)),'chalk','Activity')
    add('screen-rhythm','Screen Rhythm','Usage bars take center stage below today’s screen-time reading. Requires Usage Access.', ['activity'],
        col(row(label('SCREEN RHYTHM'),metric('activity.today',24,align='right')),chart('activity',6),label('Recorded daily activity')),'lilac','Activity')
    add('usage-spotlight','Usage Spotlight','A centered screen-time metric and refresh action. Usage Access is optional.', ['activity'],
        col(label('TODAY / SCREEN TIME',align='center'),metric('activity.today',44,5,align='center'),label('Refresh activity',action='refresh',align='center')),'mint','Activity')
    add('activity-footer','Activity Footer','A broad usage chart with a compact reading beneath it. Requires Usage Access.', ['activity'],
        col(chart('activity',6),gap(),row(label('Today'),metric('activity.today',26,align='right'))),'ice','Activity')
    add('usage-receipt','Usage Receipt','A monospace daily usage summary with a compact chart. Usage Access is optional.', ['activity'],
        col(label('DEVICE / ACTIVITY'),row(label('Today'),metric('activity.today',30,align='right'),flex=3),chart('activity',3),label('Refresh snapshot',action='refresh')),'amber','Activity')
    add('activity-sidebar','Activity Sidebar','A tall usage chart beside a serif daily reading. Requires Usage Access.', ['activity'],
        row(chart('activity',4),gap(),col(label('TODAY'),metric('activity.today',30,4),label('Screen time'),flex=3)),'rose','Activity')

def storage():
    add('storage-dial','Storage Dial','Used-storage ring beside free and total device capacity.', ['storage'],
        row(ring(4),gap(),col(label('FREE SPACE'),metric('storage.free',28,3),label('TOTAL CAPACITY'),t('storage.total',16,2,'accent'),flex=4)),'ice','Storage')
    add('capacity-ledger','Capacity Ledger','Free, used and total storage arranged as labeled rows.', ['storage'],
        col(label('DEVICE / STORAGE'),row(label('Free'),metric('storage.free',28,align='right'),flex=3),row(label('Used'),t('storage.used',18,1,'accent',align='right'),flex=2),row(label('Total'),t('storage.total',16,1,'primary',align='right'),flex=2)),'chalk','Storage')
    add('space-spotlight','Space Spotlight','A large centered free-space reading with total capacity beneath.', ['storage'],
        col(label('AVAILABLE STORAGE',align='center'),metric('storage.free',44,5,align='center'),row(label('Total capacity'),t('storage.total',14,1,'accent',align='right'))),'mint','Storage')
    add('storage-orbit','Storage Orbit','A central storage ring with the free capacity in a footer.', ['storage'],
        col(label('STORAGE / USED',align='center'),ring(6),row(label('Free'),t('storage.free',16,1,'accent',align='right'))),'lilac','Storage')
    add('capacity-split','Capacity Split','Free and total storage given equal room in a two-column layout.', ['storage'],
        col(label('CAPACITY'),row(col(label('FREE'),metric('storage.free',30,4)),gap(),col(label('TOTAL'),metric('storage.total',30,4)),flex=5),row(label('Used'),t('storage.used',14,1,'accent',align='right'))),'rose','Storage')
    add('storage-sidebar','Storage Sidebar','A small storage ring with an oversized free-space figure.', ['storage'],
        row(col(label('ROOM TO KEEP'),metric('storage.free',38,5),label('Available on device'),flex=5),gap(),ring(3)),'amber','Storage')

def notes():
    add('note-manuscript','Note Manuscript','A roomy serif note with an edit footer. Uses your shared local note.', ['note'],
        col(label('A THOUGHT TO KEEP'),metric('note.text',25,6,action='note'),label('Tap to edit',action='note')),'rose','Notes')
    add('note-terminal','Note Terminal','Your local note in a compact monospace memo layout.', ['note'],
        col(row(label('MEMO / LOCAL'),label('Edit',action='note',align='right')),metric('note.text',22,6,action='note'),label('Saved on this phone')),'chalk','Notes')
    add('note-centerpiece','Note Centerpiece','A centered note card with a large tappable writing area.', ['note'],
        col(label('KEEP IN MIND',align='center'),metric('note.text',28,6,action='note',align='center'),label('Tap to write',action='note',align='center')),'lilac','Notes')
    add('note-margin','Note Margin','An asymmetric memo with a slim label column and a wide editable note.', ['note'],
        row(col(label('NOTE'),gap(4),label('Edit',action='note'),flex=2),gap(),metric('note.text',26,6,action='note')),'mint','Notes')
    add('note-open-page','Note Open Page','Your note fills a quiet glass page with an unobtrusive edit label.', ['note'],
        col(metric('note.text',32,7,action='note'),row(label('QUICK NOTE'),label('Edit note',action='note',align='right'))),'ice','Notes')
    add('note-pocket','Note Pocket','An amber memo with a generous writing area and small heading.', ['note'],
        col(row(label('POCKET NOTE'),gap(),label('Edit',action='note',align='right')),gap(),metric('note.text',24,6,action='note')),'amber','Notes')

def dates():
    add('date-almanac','Date Almanac','An oversized day beside today’s date. Tap anywhere to open the calendar.', ['calendar'],
        row(metric('date.day',56,3),gap(),col(label('TODAY'),metric('date.label',22,3),label('Open calendar'),flex=5),action='calendar'),'rose','Calendar')
    add('date-marquee','Date Marquee','Today’s full date centered on a spacious glass card.', ['calendar'],
        col(label('TODAY',align='center'),metric('date.label',42,5,align='center'),label('Open calendar',align='center'),action='calendar'),'ice','Calendar')
    add('day-monument','Day Monument','A large centered day numeral with today’s date underneath.', ['calendar'],
        col(metric('date.day',56,6,align='center'),t('date.label',18,2,'accent',align='center'),action='calendar'),'lilac','Calendar')
    add('date-ticket','Date Ticket','A monospace date ticket with a clear calendar action.', ['calendar'],
        col(label('TODAY / LOCAL DATE'),row(metric('date.day',56,2),gap(),metric('date.label',24,5),flex=5),label('View calendar',action='calendar')),'chalk','Calendar')
    add('date-corner','Date Corner','A right-aligned date with a large day numeral below.', ['calendar'],
        col(label('TODAY',align='right'),t('date.label',20,2,'accent',align='right'),metric('date.day',56,5,align='right'),action='calendar'),'mint','Calendar')
    add('calendar-invitation','Calendar Invitation','An understated date card that opens the built-in calendar panel.', ['calendar'],
        col(metric('date.label',36,4),gap(),row(label('Calendar'),label('Tap to open',align='right')),action='calendar'),'amber','Calendar')

def combinations():
    specs=[
      ('day-and-note','Day and Note','calendar','note','rose'),
      ('day-and-charge','Day and Charge','calendar','battery','mint'),
      ('day-and-space','Day and Space','calendar','storage','ice'),
      ('day-and-usage','Day and Usage','calendar','activity','chalk'),
      ('note-and-charge','Note and Charge','note','battery','amber'),
      ('note-and-space','Note and Space','note','storage','mint'),
      ('note-and-usage','Note and Usage','note','activity','rose'),
      ('power-and-space','Power and Space','battery','storage','chalk'),
      ('power-and-usage','Power and Usage','battery','activity','lilac'),
      ('space-and-usage','Space and Usage','storage','activity','amber'),
    ]
    def panel(source):
        if source=='calendar': return col(label('TODAY'),metric('date.day',52,4),t('date.label',13,1,'accent'),action='calendar',flex=4)
        if source=='note': return col(label('QUICK NOTE'),metric('note.text',20,5,action='note'),label('Edit note',action='note'),flex=4)
        if source=='battery': return col(label('BATTERY'),metric('battery.level',34,3),label('battery.status'),chart('battery',2),flex=4)
        if source=='storage': return col(label('STORAGE'),ring(5),t('storage.free',15,1,'accent'),flex=4)
        if source=='activity': return col(label('SCREEN TIME'),metric('activity.today',26,2),chart('activity',4),flex=4)
        raise ValueError(source)
    for id,name,a,b,palette in specs:
        desc={'calendar':'today’s date','note':'your local note','battery':'battery charge','storage':'storage capacity','activity':'screen usage'}
        detail=f'{desc[a].capitalize()} and {desc[b]} in separate columns.'
        if 'activity' in (a,b): detail+=' Usage Access is optional.'
        add(id,name,detail,[a,b],row(panel(a),gap(),panel(b)),palette,'Pairs')
    add('daily-brief','Daily Brief','Today’s date, battery charge and free storage in a compact daily summary.', ['calendar','battery','storage'],
        col(t('date.label',18,2,'accent',action='calendar'),row(col(label('BATTERY'),metric('battery.level',32,4)),gap(),col(label('FREE SPACE'),metric('storage.free',28,4)),flex=5),label('Refresh readings',action='refresh')),'mint','Summaries')
    add('device-ledger','Device Ledger','Battery, free storage and today’s screen usage in three rows. Usage Access is optional.', ['battery','storage','activity'],
        col(label('DEVICE / SUMMARY'),row(label('Battery'),metric('battery.level',24,align='right'),flex=2),row(label('Free space'),metric('storage.free',24,align='right'),flex=2),row(label('Screen time'),metric('activity.today',24,align='right'),flex=2)),'chalk','Summaries')

def write_json(path, value):
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    battery(); activity(); storage(); notes(); dates(); combinations()
    assert len(ITEMS)==42
    catalog=json.loads((ROOT/'catalog.json').read_text())
    ids={d['id'] for _,_,d,_ in ITEMS}
    catalog['designs']=[e for e in catalog['designs'] if e['id'] not in ids]
    for name,description,d,group in ITEMS:
        folder=ROOT/'designs'/d['id'];folder.mkdir(exist_ok=True)
        write_json(folder/'design.json',d)
        render(d,folder/'preview.png')
        catalog['designs'].append({'id':d['id'],'name':name,'description':description,'version':1,'minRenderer':1,
            'design':{'path':f'designs/{d["id"]}/design.json','sha256':digest(folder/'design.json')},
            'preview':{'path':f'designs/{d["id"]}/preview.png','sha256':digest(folder/'preview.png')}})
    assert len(catalog['designs'])<=60
    write_json(ROOT/'catalog.json',catalog)
    lines=['# Widget collection','',
      '42 additional dashboard designs for RedRose Launcher 1.0.4 (8), using renderer 1.',
      'The collection and five starter designs provide 47 dashboard widgets.',
      '', 'Open **Add widget → Widget catalog**, refresh, install, then **Add to dashboard**.',
      'The device caches at most 24 installed designs; choose the ones you use.', '',
      'Previews are illustrative renders using fictional values and a dark sample backdrop.',
      'The app supplies live values, wallpaper glass, bundled fonts and interaction behavior.',
      'All note designs edit the same local quick note.',
      'Usage Access is optional. Without it, any design declaring activity shows the app’s',
      'Enable Usage Access control in place of the whole layout.',
      'Battery and storage show an em dash until data is available. Charts need recorded history.',
      'Calendar opens the existing calendar panel; no event or task feed is implied.',
      'Editing notes and opening calendar require an unlocked phone.', '',
      'No clocks, network services, external fonts or new device capabilities are added.', '']
    for group in dict.fromkeys(item[3] for item in ITEMS):
        lines += [f'## {group}','','| Design | Details | Preview |','| --- | --- | --- |']
        for name,desc,d,g in ITEMS:
            if g==group:
                base=f'designs/{d["id"]}'
                lines.append(f'| [{name}]({base}/design.json) | {desc} | <img src="{base}/preview.png" width="240" alt="{name} illustrative preview"> |')
        lines.append('')
    (ROOT/'COLLECTION.md').write_text('\n'.join(lines))
    print('Generated 42 designs and previews; catalog has',len(catalog['designs']),'entries.')

if __name__=='__main__': main()

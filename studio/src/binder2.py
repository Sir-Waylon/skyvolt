# -*- coding: utf-8 -*-
"""Fletcher SciOly binders: Circuit Lab B and Meteorology B. Cover, spine, contents, tab dividers, content.
Usage: python3 src/binder2.py   -> writes src/binder_cl.html, src/binder_met.html (+ PDFs via mkbinder.js)"""
import sys,re,html as H,os,json
sys.path.insert(0,'src')
import deep as D
import binder_cl as B
import binder_met as M
import binder_cl2 as C2
import math
from crash import T,_sheet
NOTES=os.environ.get('BINDER_NOTES',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','binder_notes.txt'))
CSS=open('src/binder.css',encoding='utf8').read()
H2=('Item','Detail')

def listify(h):
    # two-column tables whose second column is prose become lists; lookup tables stay tables
    def rep(m):
        head=re.findall(r'<th>(.*?)</th>',m.group(1))
        rows=re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>',m.group(2),re.S)
        if len(head)!=2 or not rows or len(rows)!=m.group(2).count('<tr>'):return m.group(0)
        if sum(len(re.sub('<[^>]+>','',b)) for a,b in rows)/len(rows)<30:return m.group(0)
        return '<ul class="kv">'+''.join('<li><strong>%s.</strong> %s</li>'%(a.rstrip('.:'),b) for a,b in rows)+'</ul>'
    return re.sub(r'<div class="tbl"><table[^>]*><thead><tr>(.*?)</tr></thead><tbody>(.*?)</tbody></table></div>',rep,h,flags=re.S)
def fix_sheet(h):  # existing sheets: make first column text, add class
    return h
def esc(s):return H.escape(s,quote=False)
def inline(s):
    s=re.sub(r'\\([\-\+=\*_\.\(\)\[\]#>~|])',r'\1',s)
    s=esc(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    return s.replace('x ','× ') if False else s
def notes_pages():
    txt=open(NOTES,encoding='utf8').read().replace('\r','')
    lines=[l.rstrip() for l in txt.split('\n')]
    out=[];cur=None;buf=[];tab=None;rows=[]
    def flushtable():
        nonlocal rows,buf
        if rows:
            head=rows[0];body=rows[1:]
            t='<div class="tbl"><table class="nofirst"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(''.join('<th>%s</th>'%inline(c) for c in head),''.join('<tr>%s</tr>'%''.join('<td>%s</td>'%inline(c) for c in r) for r in body))
            buf.append(t);rows=[]
    def flushpage():
        nonlocal buf,tab
        flushtable()
        if tab is not None:out.append((tab,''.join(buf)))
        buf=[]
    for l in lines:
        if not l.strip():flushtable();continue
        if re.match(r'^Page \d+ of \d+',l.strip()) or l.strip().startswith('Severe Weather & Storms \\- Binder Notes'):continue
        m=re.match(r'^Tab (\d+): (.+)$',l.strip())
        if m:
            flushpage();tab=(int(m.group(1)),m.group(2).strip());continue
        if tab is None:continue
        if l.startswith('|'):
            cells=[c.strip() for c in l.strip().strip('|').split('|')]
            if all(re.match(r'^:?-+:?$',c) for c in cells):continue
            rows.append(cells);continue
        flushtable()
        buf.append('<p>%s</p>'%inline(l.strip()))
    flushpage()
    pages=[]
    for (n,t),body in out:
        pages.append('<article class="page"><h2>Team notes, tab %d: %s</h2><p class="tag">Source: Severe Weather &amp; Storms binder notes (team document). Reproduced as written, restyled for print.</p>%s</article>'%(n,esc(t),body))
    return pages

def sp_pages():
    S=[]
    S.append(B.sheet('Starter pack: event rules and topic list','Source: Meteorology 2027 Starter Pack (built from the 2027 Draft Rules). Section and topic numbers match the rules.',
      T([('Event','Division B, Severe Weather &amp; Storms. Team of up to 2. About 50 minutes, exam or stations.'),
         ('Binder','One three-ring binder of any size, any information, attached with the rings. Nothing removed at stations. <strong>A U.S. map with state names must be in the binder.</strong>'),
         ('Calculators','Two Class II calculators.'),
         ('Question mix','At least 50% of questions interpret weather data: maps, graphs, images, photos, charts, tables.'),
         ('Named resources','graphical.weather.gov, spc.noaa.gov, nhc.noaa.gov, weather.gov/hazstat.'),
         ('Case data','Analysis of severe weather and storm data from 2022 to 2027, plus the required historic events.'),
         ('Change from 2025–26','Last year was Everyday Weather. Atmosphere layers, insolation, everyday clouds, space weather are no longer in scope.')],('Item','Rule')),
      ))
    S.append(B.sheet('Starter pack: topics i to xv (Section 3.c)','Each topic is listed with where it shows up on the test.',
      T([('i Observation technologies','ASOS, mesonets, radiosondes, buoys, aircraft; Doppler radar products; satellite (visible, IR, water vapour).'),
         ('ii Forecasting data types','Surface maps, station models, METAR; upper-air charts at 850, 700, 500, 300 mb; hodographs; models; Stüve/Skew-T; LCL and CAPE (States/Nationals).'),
         ('iii Factors leading to severe weather','Large-scale circulation, jet streams, stability, air masses and fronts, shear, atmospheric rivers, drylines, oceans (fetch, heat content, wake), topography.'),
         ('iv Clouds','Cumulonimbus, wall, shelf, funnel, mammatus.'),
         ('v Droughts and heat waves','Definitions, causes (blocking ridges), effects.'),
         ('vi Precipitation','Collision-coalescence, Bergeron, riming, aggregation; types; impacts; IDF curves (States/Nationals).'),
         ('vii Lightning','Charge separation, four types, detection.'),
         ('viii Severe thunderstorms','Single-cell, multicell, supercell, MCC; life cycle.'),
         ('ix Winds','Straight-line, downdraft, downburst (micro under 4 km, macro 4 km or more), gust front, squall line, derecho, downslope.'),
         ('x Tornadoes and waterspouts','Formation, F and EF scales, radar signatures.'),
         ('xi Hurricanes, typhoons, cyclones','Life cycle, tracks, structure, Saffir-Simpson, storm surge, radar and satellite.'),
         ('xii Severe winter storms','Blizzards, nor’easters, lake effect, ice storms.'),
         ('xiii Hazards','Primary hazard per storm; cascading hazards.'),
         ('xiv Weather safety','Watch, warning, advisory; preparedness; reliable sources.'),
         ('xv Historic events and cases','Named list; 2022–2027 data analysis.')],('Topic','Where it shows up'))))
    S.append(B.sheet('Starter pack: signatures, scales and quick reference','Know these cold. Radar signatures are tested as images, not only as words.',
      B.tb(['EF scale','Wind (mph)','Saffir-Simpson','Wind (mph)'],[('EF0','65–85','Cat 1','74–95'),('EF1','86–110','Cat 2','96–110'),('EF2','111–135','Cat 3 (major)','111–129'),('EF3','136–165','Cat 4 (major)','130–156'),('EF4','166–200','Cat 5 (major)','157 or more'),('EF5','over 200','','')],'nofirst'),
      T([('Cutoff date','Before Feb 1, 2007: original F scale. On or after: Enhanced Fujita. Check the date in the question first.'),
         ('Radar clues','Hook echo (rain or debris wraps the mesocyclone). TVS (tight inbound/outbound couplet). Debris ball (low CC inside the reflectivity). Bow echo (straight-line wind, sometimes embedded tornadoes). Fine line (gust front).'),
         ('Downbursts','Microburst under 4 km (about 2.5 mi) wide. Macroburst 4 km or more.'),
         ('Blizzard','All four: wind or gusts 35 mph or more, falling or blowing snow, visibility under ¼ mile, for 3 hours or more.'),
         ('Hurricane eye','Calm, often 20–40 miles across. Eyewall: strongest wind and rain. Spiral bands can make tornadoes.'),
         ('Primary hazards','Tornado: rotating wind and debris. Hurricane: surge, wind, inland flooding. Severe thunderstorm: hail, wind, lightning. Winter storm: snow and ice load, low visibility. Flash flood: rapid rise. Heat wave: heat illness.'),
         ('Case-study approach','1) Identify the storm type. 2) Find the data and image clues. 3) Apply the matching scale or signature. 4) Check any date against the cutoffs.'),
         ('Study strategy','Master radar signatures. Know EF and Cat scales exactly. Read station models, METARs and Stüve diagrams until automatic. Know the category of each historic event. Put the U.S. map in the binder.')],('Topic','Rule'))))
    return S

def sample_page():
    return B.sheet('2027 sample test (Regional): what it looked like','Source: the 2027 Division B sample test, 30 questions. Easier than most invitational tests, so treat it as the floor.',
      T([('Format','30 questions: 21 multiple choice, 4 select-all, 5 short answer. Metric units with correct significant figures. Five questions use figures from a separate image document.'),
         ('Topics hit','Ohm, Ampère, Volta names; Coulomb’s law; static buildup; AC vs DC; units; series and parallel rules; open and short circuits; fuse; GFCI; diode and LED; logic gates; resistor symbol; colour code.'),
         ('Select-all answers','Units: ampere, ohm, volt (power is NOT the volt). Resistor symbol: limits current and dissipates heat. Diodes: semiconductor, one direction, LED is a diode. Basic gates: AND, OR, NOT.'),
         ('Short 26','Ohm’s law: R = 9 V / 3 A = <strong>3 Ω</strong>. Show the work.'),
         ('Short 27','Brown, black, red, gold = 10 × 10² = <strong>1 kΩ, ±5%</strong>.'),
         ('Short 28','Fuse: a thin wire melts and is replaced after one use. Breaker: trips by heat or magnetic action and is reset.'),
         ('Short 29','OR: 00→0, 01→1, 10→1, 11→1.'),
         ('Short 30','The charged balloon polarises the wall: charges in the wall shift, the near side becomes opposite, and the attraction holds it. The wall is neutral overall.')],('Item','Detail')))

TABS_CL=[
 ('Rules and strategy','What the event is, the 2027 scope, and how to score on a hard test.',[('d',12),('d',13)],['How to score on a hard test','scio.ly checklist for the 2027 test','2027 sample test']),
 ('Units and formulas','Prefixes, significant figures, and every formula in one place.',['A0',('d',0),('d',7)],None),
 ('Circuit solving','Series, parallel, dividers, bridges, then worked examples with numbers.',[('d',1),'A2','A3','A4',('d',11)],None),
 ('Components and logic','Resistor colour code, diodes and LEDs, control devices, gates and binary.',['A1',('d',3),('d',5),('d',4),'A8'],None),
 ('Hands-on station','Meters, breadboard, task playbooks, troubleshooting and AC basics.',['A6','A7',('d',2),'A9'],None),
 ('History and static','Names, years and static electricity: fast points.',[('d',6)],None),
 ('Advanced (Division C level)','Capacitors, inductors, transformers, magnetism. Invitational exams have used them.',[('d',9),('d',10),('d',11)],None),
 ('Past tests and practice','The Monta Vista test, the 2027 sample test and practice problems.',[('d',8),'S','A10'],None)]
def dedupe(items):return items

def build_cl():
    A=B.pages()   # 10 pages: 0 units,1 colour,2 ws1,3 ws2,4 kirchhoff,5 meters,6 breadboard,7 logic,8 ac,9 practice
    amap={'A%d'%i:A[i] for i in range(len(A))}
    CLs=D.CL
    tabs=[]
    seen=set()
    spec=[
     ('Rules and strategy','What the event is, the 2027 scope and how to score on a hard test.',[('d',13),('d',12)],['Circuit Lab 14: scio.ly checklist','Circuit Lab 13: how to score on a hard test']),
     ('Units and formulas','Prefixes, significant figures and every formula in one place.',['A0',('d',0),('d',7)],['Units, prefixes, significant figures','Circuit Lab 1: formulas','Circuit Lab 8: Kirchhoff, DC and AC, units']),
     ('Circuit solving','Series, parallel, dividers and bridges, then worked examples with numbers.',[('d',1),'A2','A3','A4','A5'],['Circuit Lab 2: series, parallel, bridges','Worked examples 1 to 4']),
     ('Components and logic','Resistor colour code, diodes and LEDs, control devices, gates and binary.',['A1',('d',3),('d',5),('d',4),'A8'],['Colour code','Diodes and LEDs','Control devices and safety','Digital logic']),
     ('Hands-on station','Meters, breadboard, task playbooks, the three-way switch lab and AC basics.',['A6','A7',('d',2),'SW3','A9'],['Meters and measurement','Breadboard','Task playbooks','Three-way switch lab','AC and DC']),
     ('History and static','Names, years and static electricity: fast points.',[('d',6)],['Circuit Lab 7: history and static']),
     ('Advanced (Division C level)','Capacitors, inductors, transformers and magnetism. Invitational exams have used them.',[('d',9),('d',10),('d',11)],['Capacitors and RC','Inductors, transformers, magnetism','Advanced network methods']),
     ('Past tests and practice','Past tests, worked solutions, the 2027 sample test and practice problems.',[('d',8),'UC','UCW','UCW2','UCD','S','A10'],['Monta Vista past test','Chicago 2025: what it asked','Chicago 2025: worked solutions','Chicago 2025: more solutions','Chicago 2025: key check','2027 sample test','Practice problems with answers'])]
    for name,lead,items,contents in spec:
        pages=[]
        for it in items:
            if isinstance(it,tuple):pages.append(CLs[it[1]])
            elif it=='S':pages.append(sample_page())
            elif it in ('UC','UCW','UCW2','UCD','SW3'):pages.append(C2.pages()[{'UC':'uc','UCW':'ucw','UCW2':'ucw2','UCD':'ucd','SW3':'sw3'}[it]])
            else:pages.append(amap[it])
        tabs.append((name,lead,contents,pages))
    return tabs

def build_met():
    MTs=D.MT;N=notes_pages();SP=sp_pages();X=M.pages()
    spec=[
     ('Rules and strategy','The event rules, topic list, units and the answer pattern.',[SP[0],SP[1],MTs[10],MTs[7]],['Event rules','Topics i to xv','Units and quick rules','Speed and accuracy on an easy test']),
     ('Tools, satellite and radar','Observation tools, satellite types, radar products and agencies.',[MTs[11],MTs[9],X['radar']],['Tools and products','Reading skew-T, hodograph, radar','Radar, satellites, warnings']),
     ('Maps, METAR and soundings','Station model, fronts, METAR, stability, hodographs and the jet stream.',[MTs[0],MTs[12],MTs[2],X['dyn']],['Station model and METAR','Fronts, soundings, hodographs','Upper air and skew-T','Jet streaks, shear, dryline']),
     ('Storms and tornadoes','Clouds, thunderstorms, hail, tornadoes, radar clues and scales.',[X['clouds'],MTs[3],MTs[4],MTs[13],X['tor'],SP[2],X['scales'],X['scales2']],['Ten cloud genera','Thunderstorms','Tornadoes and radar','Hail, wind, floods','Tornado guide','Signatures and scales','Beaufort scale','EF, Saffir-Simpson, thresholds']),
     ('Windstorms','Straight-line wind from definitions to derechos, plus regional winds.',[X['w1'],X['w2'],X['w3'],X['w4'],X['w5']],['Definitions, forces, units','Downbursts and microbursts','Bow echoes and derechos','Gust fronts, haboobs, regional winds','Extratropical storms']),
     ('Hurricanes, winter, heat','Hurricanes, winter storms, drought, heat and oceans.',[MTs[5],X['tc'],X['winter'],X['ocean']],['Hurricanes, winter, wind, heat, floods','Hurricane physics and records','Winter storms in depth','Oceans, mountains, landfall']),
     ('Historic events and safety','The required historic events, case studies and safety rules.',[X['hist1'],X['hist2'],MTs[14],X['safe']],['Hurricanes, winter, drought','Outbreaks, floods, windstorms','Safety and historic storms','Wind safety']),
     ('Calculations','Formula, example, answer for every number question.',[MTs[1],MTs[8]],['Calculations','Advanced calculations']),
     ('Past tests and practice','A past test, a severe storms test digest and 32 practice questions.',[MTs[6],X['past'],X['qa']],['Monta Vista test','Severe Storms test digest','32 practice questions']),
     ('Team notes (full)','The team’s binder notes, tabs 1 to 10, kept whole.',N,['Team tab 1 to tab 10 as written'])]
    return [(n,l,c,p) for n,l,p,c in spec]

PAL=['#0b6b45','#1b57b5','#8a4b00','#6a3a95','#a3302a','#0b6a73','#4f5d2a','#4a4f5c']
def tracesvg(acc):
    return ('<svg class="trace" viewBox="0 0 360 360" role="presentation" aria-hidden="true" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
     '<path d="M360 40 H250 V120 H190 V200 H120 V280 H40"/><path d="M360 110 H300 V170 H250"/><path d="M360 240 H280 V320 H180"/><path d="M190 120 V60 H140"/>'
     '<circle cx="250" cy="120" r="7" fill="%s"/><circle cx="190" cy="200" r="7" fill="%s"/><circle cx="120" cy="280" r="7"/><circle cx="140" cy="60" r="7"/><circle cx="40" cy="280" r="7"/><circle cx="180" cy="320" r="7"/></svg>')%(acc,acc,acc)

def capy(w=300,extra=''):
    return ('<svg class="capy" viewBox="0 0 400 250" width="%d" role="img" aria-label="Illustration of a capybara" xmlns="http://www.w3.org/2000/svg" stroke-linejoin="round" stroke-linecap="round">'
     '<ellipse cx="205" cy="226" rx="165" ry="9" fill="#e4e8ee"/>'
     '<rect x="96" y="182" width="28" height="44" rx="12" fill="#8f6a43" stroke="#6e4b2a" stroke-width="3"/>'
     '<rect x="138" y="184" width="28" height="42" rx="12" fill="#7a5936" stroke="#6e4b2a" stroke-width="3"/>'
     '<rect x="282" y="184" width="30" height="42" rx="12" fill="#7a5936" stroke="#6e4b2a" stroke-width="3"/>'
     '<rect x="320" y="180" width="30" height="46" rx="12" fill="#8f6a43" stroke="#6e4b2a" stroke-width="3"/>'
     '<path d="M70 150C70 100 130 88 210 88C300 88 352 108 354 160C356 200 326 206 300 206L110 206C85 204 70 180 70 150Z" fill="#b98a5b" stroke="#6e4b2a" stroke-width="3"/>'
     '<path d="M20 150C12 120 28 96 62 88L112 84C140 90 148 120 142 152C138 176 120 190 90 192C50 194 24 176 20 150Z" fill="#c59a6a" stroke="#6e4b2a" stroke-width="3"/>'
     '<ellipse cx="27" cy="128" rx="9" ry="14" fill="#4b3320"/><ellipse cx="122" cy="90" rx="10" ry="7" fill="#8f6a43" stroke="#6e4b2a" stroke-width="2.5"/>'
     '<circle cx="72" cy="108" r="5.5" fill="#2a1c10"/><circle cx="74" cy="106" r="1.6" fill="#fff"/>'
     '<path d="M26 162Q48 172 70 162" fill="none" stroke="#6e4b2a" stroke-width="3"/>%s</svg>')%(w,extra)
EXTRA_CL='<path d="M92 36L74 66H92L84 92L112 54H94L102 36Z" fill="#f1c40f" stroke="#8a6d00" stroke-width="2.5"/>'
EXTRA_MET='<g fill="#dbe7fb" stroke="#1b57b5" stroke-width="2.5"><circle cx="86" cy="54" r="14"/><circle cx="106" cy="46" r="18"/><circle cx="130" cy="56" r="13"/><rect x="82" y="54" width="54" height="14" rx="7" stroke="none"/></g>'

def cover(kind):
    cl=kind=='cl'
    title='Circuit Lab B' if cl else 'Meteorology B'
    sub='2027 Science Olympiad, Division B. Formulas, worked examples, hands-on playbooks and past tests.' if cl else '2027 Science Olympiad, Division B: Severe Weather &amp; Storms. Rules, radar, calculations, team notes and past tests.'
    return ('<header class="cover"><div class="rule"></div><p class="kicker">Fletcher SciOly · 2027 season</p><h1>%s</h1><p class="sub">%s</p>%s%s'
     '<div class="fields"><div><span>Team</span></div><div><span>Event date</span></div><div><span>Names</span></div><div><span>School</span></div></div>'
     '<div class="foot"><span>Division B · Three-ring binder</span><span>Fletcher SciOly</span></div></header>')%(title,sub,tracesvg('#0b6b45' if cl else '#1b57b5'),capy(422,EXTRA_CL if cl else EXTRA_MET))

SIZES=[('s05','0.5 in',100),('s1','1 in',200),('s15','1.5 in',300),('s2','2 in',400),('s3','3 in',600)]
WID={'s05':.75,'s1':1.25,'s15':1.75,'s2':2.25,'s3':3.25}
def spine(kind,n=None):
    t='Circuit Lab B' if kind=='cl' else 'Meteorology B'
    def strip(c,lab,_):
        w=WID[c]
        return '<div class="spine %s"><div class="bar"></div>%s<div class="txt"><b>%s</b><u>Fletcher SciOly · 2027</u></div><em>%s</em></div>'%(c,capy(int(w*72*.62),EXTRA_CL if kind=='cl' else EXTRA_MET),t,lab)
    sheets=math.ceil(n/2) if n else None
    rec=None
    if sheets:
        for c,lab,cap in SIZES:
            if cap>=sheets*2:rec=lab;break
    cap=('<div class="cap"><h3>Which binder size</h3><ul class="kv">'+''.join('<li><strong>%s.</strong> about %d sheets%s</li>'%(lab,cp,' (fits this binder)' if lab==rec else '') for c,lab,cp in SIZES)+'</ul>'
         +('<p>This binder prints to about %d sheets double-sided, or %d single-sided. Capacities are rough for 20 lb paper with round rings.</p>'%(sheets,n) if sheets else '')
         +'<p>Dividers on card stock and sheet protectors add bulk. Leave a quarter of the rings free for notes.</p></div>')
    h='<section class="spinepg"><h2>Spine labels</h2><p class="tag">Cut along the dashed lines and slide the strip into the clear sleeve on the spine. Trim the width if your sleeve is narrower.</p>'
    return (h+'<div class="strips">'+''.join(strip(*x) for x in SIZES[:3])+cap+'</div></section>'
            '<section class="spinepg"><h2>Spine labels, wide binders</h2><p class="tag">For 2 inch and 3 inch binders.</p><div class="strips">'+''.join(strip(*x) for x in SIZES[3:])+'</div></section>')

def toc(tabs,pages,kind):
    items=''
    for i,(n,l,c,p) in enumerate(tabs):
        items+='<li><span class="n" style="background:%s">%d</span><span class="tt"><b>%s</b><small>%s</small></span></li>'%(PAL[i%len(PAL)],i+1,esc(n),esc(l))
    how=('<div class="howto"><h3>How to use this binder</h3><ul><li>Print in colour on Letter paper, dividers on card stock. Left margin is 1 inch for punching.</li><li>Pages have no numbers on purpose: find things by tab. Each divider lists what is inside.</li><li>%s</li></ul></div>')%('One binder only at the competition. Everything must be on the rings.' if kind=='met' else 'Circuit Lab notes can be loose pages. Check the current rules for what is allowed.')
    return '<section class="toc"><h2>Contents</h2><p class="tag">Find everything by tab. Tab names are printed at the top of each page.</p><ol>%s</ol>%s</section>'%(items,how)

def divider(i,n,name,lead,contents,total):
    step=min(1.0,8.9/total);top=0.7+i*step
    li=''.join('<li>%s</li>'%esc(c) for c in contents)
    return ('<section class="divider" style="--accent:%s"><div class="tabmark" style="top:%.2fin;height:%.2fin;background:%s"><i>TAB %d</i></div><div class="num">%d</div><h2>%s</h2><p class="lead">%s</p><div class="inside"><h3>In this tab</h3><ul>%s</ul></div></section>')%(PAL[i%len(PAL)],top,step-0.04,PAL[i%len(PAL)],i+1,i+1,esc(name),esc(lead),li)

def notespage():
    return '<article class="page notes"><h2>My notes</h2><p class="tag">Write what you learned from practice tests: mistakes, tricks, numbers to remember.</p>'+''.join('<div></div>' for _ in range(21))+'</article>'

def doc(kind,tabs,pages,n=None):
    cls='m' if kind=='met' else ''
    name='Circuit Lab B binder' if kind=='cl' else 'Meteorology B binder'
    body=[cover(kind),spine(kind,n),toc(tabs,pages,kind)]
    for i,(nm,l,c,p) in enumerate(tabs):
        body.append(divider(i,len(tabs),nm,l,c,len(tabs)))
        body.extend(listify(x) for x in p)
        body.append(notespage())
    return '<!doctype html><html lang="en" class="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s · Fletcher SciOly</title><style>%s</style></head><body><main>%s</main></body></html>'%(cls,name,CSS,''.join(body))

if __name__=='__main__':
    pg=json.load(open('src/binder_pages.json')) if os.path.exists('src/binder_pages.json') else {}
    for kind,fn in (('cl',build_cl),('met',build_met)):
        tabs=fn()
        h=doc(kind,tabs,{},pg.get('n_'+kind))
        open('src/binder_%s.html'%kind,'w',encoding='utf8').write(h)
        json.dump([(n,len(p)) for n,l,c,p in tabs],open('src/binder_%s_tabs.json'%kind,'w'))
        print(kind,len(tabs),sum(len(p) for n,l,c,p in tabs),'content pages')

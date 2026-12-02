# -*- coding: utf-8 -*-
# 33.0: the 2027 Circuit Lab B rules leave out capacitance and inductance. Keep those banks (they matter for Hovercraft) but label them.
import json,sys
pf='events/circuit-lab-b/pack.json';d=json.load(open(pf,encoding='utf8'))
N={'cap':'Capacitors (Hovercraft only)','mag':'Coils & relays (Hovercraft only)'}
for t in d['topics']:
    if t['id'] in N:t['name']=N[t['id']]
json.dump(d,open(pf,'w'),ensure_ascii=False,separators=(',',':'));print('scopefix ok')

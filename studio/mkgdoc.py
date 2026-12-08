import sys,re,os
sys.path.insert(0,'src')
import binder2 as B2
S=os.path.dirname(os.path.abspath(__file__))+'/../'
for kind,fn,title in (('cl',B2.build_cl,'Circuit Lab B binder'),('met',B2.build_met,'Meteorology B binder')):
    tabs=fn()
    out=['<html><head><meta charset="utf-8"><title>Fletcher SciOly %s</title></head><body>'%title,'<h1>Fletcher SciOly: %s</h1><p>2027 Science Olympiad, Division B. Edit freely, then print one tab at a time. No page numbers on purpose: find things by tab.</p>'%title,'<h2>Contents</h2><ol>']
    for n,l,c,p in tabs:out.append('<li><b>%s</b>: %s</li>'%(B2.esc(n),B2.esc(l)))
    out.append('</ol>')
    for i,(n,l,c,p) in enumerate(tabs):
        out.append('<h1 style="page-break-before:always">Tab %d: %s</h1><p>%s</p>'%(i+1,B2.esc(n),B2.esc(l)))
        for x in p:
            x=B2.listify(x);x=re.sub(r'<svg.*?</svg>','',x,flags=re.S)
            x=x.replace('<article class="sheet">','<div>').replace('<article class="page">','<div>').replace('</article>','</div>')
            x=x.replace('<h2>','<h2 style="page-break-before:always">',1)
            out.append(x)
    out.append('</body></html>')
    f=S+'gdoc_%s.html'%kind;open(f,'w',encoding='utf8').write(''.join(out))

import json,subprocess,sys,re,os
from playwright.sync_api import sync_playwright
from pypdf import PdfReader,PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import glob
fp=glob.glob('/usr/share/fonts/truetype/google-fonts/ofl/firasans/FiraSans-Regular.ttf')[0]
pdfmetrics.registerFont(TTFont('Fira',fp))
FIT='''()=>{const H=902;for(const el of document.querySelectorAll('article.sheet,article.page:not(.notes)')){
 let h=el.offsetHeight;if(h>H&&h<H*1.5){el.classList.add('tight');h=el.offsetHeight;if(h>H&&h<H*1.5)el.classList.add('tighter');}}}'''
def render(kind):
    h=os.path.abspath('src/binder_%s.html'%kind);out='src/binder_%s_raw.pdf'%kind
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':648,'height':900});pg.goto('file://'+h);pg.emulate_media(media='print')
        pg.evaluate(FIT)
        pg.pdf(path=out,prefer_css_page_size=True,print_background=True);b.close()
    return out
def tabpages(raw):
    r=PdfReader(raw);res=[];names=[]
    for i,pg in enumerate(r.pages):
        t=pg.extract_text() or ''
        if 'in this tab' in t.lower():res.append(i+1)
    return res,len(r.pages)
def stamp(raw,final,label,tabstarts,tabnames):
    r=PdfReader(raw);w=PdfWriter();n=len(r.pages)
    for i,pg in enumerate(r.pages):
        if i>=1:
            wd=float(pg.mediabox.width);ht=float(pg.mediabox.height)
            import io;buf=io.BytesIO();c=canvas.Canvas(buf,pagesize=(wd,ht))
            cur=0
            for k,s in enumerate(tabstarts):
                if i+1>=s:cur=k+1
            c.setFont('Fira',8.5);c.setFillColorRGB(.34,.38,.45)
            if cur and (i+1) not in tabstarts and i+1>=3:
                c.drawString(72,ht-40,'%s  ·  Tab %d: %s'%(label,cur,tabnames[cur-1]))
            c.drawString(72,40,'Fletcher SciOly')
            c.save();buf.seek(0);pg.merge_page(PdfReader(buf).pages[0])
        w.add_page(pg)
    w.write(final)
if __name__=='__main__':
    pages=json.load(open('src/binder_pages.json')) if os.path.exists('src/binder_pages.json') else {}
    for kind,label in (('cl','Circuit Lab B'),('met','Meteorology B')):
        names=[t[0] for t in json.load(open('src/binder_%s_tabs.json'%kind))]
        raw=render(kind);ts,n=tabpages(raw)
        pages[kind]={str(i+1):s for i,s in enumerate(ts)};pages['n_'+kind]=n
        json.dump(pages,open('src/binder_pages.json','w'))
        subprocess.run(['python3','src/binder2.py'],check=True,stdout=subprocess.DEVNULL)
        raw=render(kind);ts2,n2=tabpages(raw)
        assert ts2==ts,(ts,ts2)
        stamp(raw,'src/binder_%s.pdf'%kind,label,ts2,names)
        print(kind,'pages',n2,'tabs at',ts2)

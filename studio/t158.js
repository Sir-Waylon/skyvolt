const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const srv=spawn('python3',['-m','http.server','8767'],{cwd:process.argv[2],stdio:'ignore'});await new Promise(r=>setTimeout(r,1200));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('http://localhost:8767/guides/crash-course/');
// numeric: first qc in circuit
const q=p.locator('#circuit .qc[data-k=n]').first();await q.locator('input').fill('6');await q.locator('button').click();console.log('num right:',await q.locator('.fb').textContent());
await q.locator('input').fill('5');await q.locator('button').click();console.log('num wrong:',(await q.locator('.fb').textContent()).slice(0,20));
const m=p.locator('#circuit .qc[data-k=m]').first();await m.locator('.opt[data-ok]').click();console.log('mc:',(await m.locator('.fb').textContent()).slice(0,20));
console.log('summary:',await p.locator('#circuit .qsum').first().textContent());
// wrong mc
const m2=p.locator('#met .qc[data-k=m]').first();await m2.locator('.opt:not([data-ok])').first().click();console.log('mc wrong:',(await m2.locator('.fb').textContent()).slice(0,20));
// checklist persists
const cb=p.locator('.cl[data-cid=hv] input').first();await cb.check();console.log('prog:',await p.locator('.cl[data-cid=hv] .prog').textContent());
await p.reload();console.log('after reload checked:',await p.locator('.cl[data-cid=hv] input').first().isChecked());
for(const w of [1280,390]){await p.setViewportSize({width:w,height:900});const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}));console.log(w,JSON.stringify(r))}
await p.locator('#circuit .quick').first().scrollIntoViewIfNeeded();await p.screenshot({path:'shots/cc_quick.png'});
console.log('errors',JSON.stringify(errs));await b.close();srv.kill()})()

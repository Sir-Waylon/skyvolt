const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const srv=spawn('python3',['-m','http.server','8766'],{cwd:process.argv[2],stdio:'ignore'});await new Promise(r=>setTimeout(r,1200));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8766/guides/crash-course/binder/');await p.emulateMedia({media:'print'});
await p.pdf({path:process.argv[3],format:'Letter',printBackground:true,margin:{top:'0.5in',bottom:'0.5in',left:'0.9in',right:'0.5in'}});
await p.emulateMedia({media:'screen'});
for(const [u,w] of [['/guides/crash-course/',1280],['/guides/crash-course/',390],['/guides/crash-course/binder/',390]]){await p.setViewportSize({width:w,height:900});await p.goto('http://localhost:8766'+u);const r=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}));console.log(u,w,JSON.stringify(r));await p.screenshot({path:'shots/cc_'+(u.includes('binder')?'b':'m')+w+'.png',fullPage:false})}
console.log('errors',errs.length);await b.close();srv.kill()})()

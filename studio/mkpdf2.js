const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const srv=spawn('python3',['-m','http.server','8767'],{cwd:process.argv[2],stdio:'ignore'});await new Promise(r=>setTimeout(r,1200));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1100,height:900}});
await p.goto('http://localhost:8767/guides/crash-course/deep-dive/');await p.emulateMedia({media:'print'});
await p.pdf({path:process.argv[3],format:'Letter',printBackground:true,margin:{top:'0.5in',bottom:'0.5in',left:'0.9in',right:'0.5in'}});
await p.emulateMedia({media:'screen'});
for(const w of [1280,390]){await p.setViewportSize({width:w,height:900});await p.goto('http://localhost:8767/guides/crash-course/deep-dive/');console.log(w,await p.evaluate(()=>[document.documentElement.scrollWidth>innerWidth,document.querySelectorAll('.sheet').length]))}
await b.close();srv.kill()})()

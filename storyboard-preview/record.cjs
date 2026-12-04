const {chromium}=require('playwright');const {spawn}=require('child_process');
const ANIM=`
.f{transform-origin:0 0}
.mid>*{animation:rise .45s cubic-bezier(.2,1.4,.4,1) both}
.mid>*:nth-child(2){animation-delay:.15s}.mid>*:nth-child(3){animation-delay:.3s}.mid>*:nth-child(4){animation-delay:.45s}.mid>*:nth-child(5){animation-delay:.6s}
.ttl,.hd{animation:drop .4s ease-out both}.mid{animation:fadein .2s both}
.ch{animation:ch .08s both}
.cap .hl{display:inline-block;animation:hl .4s 1.2s both}
.wave i{animation:bar .5s ease-in-out infinite alternate;transform-origin:center}
.wave i:nth-child(3n){animation-delay:-.2s}.wave i:nth-child(3n+1){animation-delay:-.35s}
img.real{animation:zoom 2s linear both}
img[src="qban.png"]{animation:bob 1s ease-in-out infinite alternate,rise .5s both}
.big,.chip{animation:pulse .6s .4s ease-in-out both}
@keyframes ch{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}@keyframes enter{from{opacity:.2;transform:translateX(60px)}to{opacity:1;transform:none}}@keyframes fadein{from{opacity:0}to{opacity:1}}@keyframes rise{from{opacity:0;transform:translateY(40px) scale(.9)}to{opacity:1;transform:none}}
@keyframes drop{from{opacity:0;transform:translateY(-30px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
@keyframes hl{from{transform:scale(1)}50%{transform:scale(1.15)}to{transform:scale(1)}}
@keyframes bar{from{transform:scaleY(.4)}to{transform:scaleY(1.1)}}
@keyframes zoom{from{transform:scale(1)}to{transform:scale(1.07)}}
@keyframes bob{from{translate:0 0}to{translate:0 -6px}}
@keyframes pulse{0%{transform:scale(1)}50%{transform:scale(1.12)}100%{transform:scale(1)}}`;
(async()=>{const v=process.argv[2],out=process.argv[3];const b=await chromium.launch();
const p=await b.newPage({viewport:{width:324,height:576},deviceScaleFactor:1080/324});
await p.goto('file://'+__dirname+'/'+v+'-remake.html');await p.evaluate(()=>document.fonts.ready);
await p.addStyleTag({content:ANIM+`body{padding:0!important;width:324px!important;overflow:hidden}h1,.sub,.t{display:none!important}.grid{display:block!important}.grid>div{display:none}.grid>div.on{display:block}.f{border-radius:0!important;border:0!important}`});
const n=await p.$$eval('.f',e=>e.length);
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',out]);
for(let i=0;i<n;i++){await p.evaluate(i=>{document.querySelectorAll('.grid>div').forEach((d,j)=>d.classList.toggle('on',j==i));const c=document.querySelectorAll('.cap')[i];if(c&&!c.dataset.done){c.dataset.done=1;let k=0;const w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT);const ns=[];while(w.nextNode())ns.push(w.currentNode);ns.forEach(t=>{const f=document.createDocumentFragment();for(const ch of t.textContent){const s=document.createElement('span');s.className='ch';s.textContent=ch;s.style.animationDelay=(0.25+k++*0.07)+'s';f.appendChild(s)}t.replaceWith(f)})}
const cell=document.querySelectorAll('.f')[i];cell.querySelectorAll('.mid *').forEach(e=>{if(e.children.length==0||e.firstChild.nodeType==3){const t=e.firstChild&&e.firstChild.nodeType==3?e.firstChild.textContent:'';const m=t.match(/^\s*([\d,]{3,})\s*$/);if(m&&!e.dataset.n){e.dataset.n=m[1].replace(/,/g,'')}}});document.getAnimations().forEach(a=>a.pause())},i);
 await p.waitForTimeout(150);
 for(let f=0;f<60;f++){await p.evaluate(t=>{document.getAnimations().forEach(a=>{a.pause();a.currentTime=t});document.querySelectorAll('.grid>div.on [data-n]').forEach(e=>{const n=+e.dataset.n,r=Math.min(1,t/1400),v=Math.round(n*(1-Math.pow(1-r,3)));e.firstChild.textContent=v.toLocaleString('en-US')})},f*1000/30);
  ff.stdin.write(await p.screenshot({type:'jpeg',quality:90}));}}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log(v,n);})();

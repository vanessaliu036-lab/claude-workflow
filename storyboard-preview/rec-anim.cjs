const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [v,dur,out]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:360,height:640},deviceScaleFactor:3});
await p.goto('file://'+__dirname+'/'+v);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','20',out]);
const N=Math.round(+dur*30);for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/30);ff.stdin.write(await p.screenshot({type:'jpeg',quality:90}));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();

// node render.cjs still <outDir> t1 t2 ...   |   node render.cjs video <song> <out.mp4> [fps] [workers]
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),path=require('path');
const [mode,...a]=process.argv.slice(2);
async function open(scale){const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:scale});
 p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+path.join(__dirname,'index.html'));await p.evaluate(()=>ready);return[b,p]}
(async()=>{
 if(mode==='still'){const[b,p]=await open(2);for(const t of a.slice(1)){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${a[0]}/still_${t}s.png`})}return b.close()}
 const[song,out]=a,fps=+(a[2]||60),N=+(a[3]||4);const[b,p]=await open(1);const D=await p.evaluate(()=>SONG.duration);await b.close();
 const F=Math.ceil(D*fps),parts=[];
 await Promise.all([...Array(N)].map(async(_,k)=>{
  const s=Math.floor(F*k/N),e=Math.floor(F*(k+1)/N),f=`${out}.part${k}.mp4`;parts[k]=f;const[b,p]=await open(1),c=await p.context().newCDPSession(p);
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',fps,'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','15','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',f],{stdio:['pipe','inherit','inherit']});
  const done=new Promise(r=>ff.on('close',r));
  for(let i=s;i<e;i++){await p.evaluate(t=>seek(t),i/fps);const j=Buffer.from((await c.send('Page.captureScreenshot',{format:'jpeg',quality:96,optimizeForSpeed:true})).data,'base64');if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();if(await done)throw Error('ffmpeg failed');await b.close();console.log('part',k,'done')}));
 fs.writeFileSync(out+'.txt',parts.map(f=>`file '${path.resolve(f)}'`).join('\n'));
 execFileSync('ffmpeg',['-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-i',song,'-map','0:v','-map','1:a','-map_metadata','-1','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',out]);
 [...parts,out+'.txt'].forEach(f=>fs.unlinkSync(f));
})();

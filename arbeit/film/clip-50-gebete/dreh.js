// node dreh.js k n [ohne]  -> teilk.mp4 (Teil k von n)
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs');const [k,n,o]=process.argv.slice(2);
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('FEHLER',e));
await p.goto('file://'+__dirname+'/film.html'+(o?'?ohne':''));await p.evaluate('bereit');const T=await p.evaluate('TOT'),N=Math.round(T*30),a=Math.floor(N*k/n),z=Math.floor(N*(+k+1)/n),f=__dirname+'/teil'+(o||'')+k;
const q=spawn('ffmpeg',('-nostdin -v error -y -f image2pipe -c:v mjpeg -framerate 30 -i - -vf scale=in_range=pc:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 18 -g 60 -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709 '+f+'.t.mp4').split(' '),{stdio:['pipe','inherit','inherit']});
for(let i=a;i<z;i++){const d=Buffer.from((await p.evaluate(`jpg(${i/30})`)).split(',')[1],'base64');if(!q.stdin.write(d))await new Promise(r=>q.stdin.once('drain',r))}
q.stdin.end();q.on('close',c=>{if(c)process.exit(1);fs.renameSync(f+'.t.mp4',f+'.mp4');console.log('fertig',k,z-a);process.exit(0)})})();

import path from 'node:path';
import fs from 'node:fs/promises';
import {fileURLToPath,pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(import.meta.url);
const {chromium}=require(path.resolve(root,process.env.PLAYWRIGHT_MODULE||'.git/local-preparacao/qa-p2/node_modules/playwright'));
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
try {
 const page=await browser.newPage({viewport:{width:1280,height:720}});
 await page.goto(pathToFileURL(path.join(root,'docs/13-pitch-final/pitch.html')).href);
 await page.emulateMedia({media:'print'});
 await page.evaluate(()=>document.fonts.ready);
 const result=await page.evaluate(()=>({
  slides:document.querySelectorAll('.slide').length,
  images:[...document.images].map(i=>({src:i.getAttribute('src'),loaded:i.complete&&i.naturalWidth>0})),
  overflow:[...document.querySelectorAll('.slide')].flatMap(s=>{
   const bounds=s.getBoundingClientRect(), footer=s.querySelector('.footer').getBoundingClientRect();
   return [...s.querySelectorAll('h1,h2,p,article,a,img,.course-band,.takeaway,.statement,.note,.dark-callout,.metrics,.support-row,.timeline,.changes,.demo-steps,.teacher-bottom,.next,.brand,.journey')].filter(el=>!el.closest('.footer')).flatMap(el=>{
    const r=el.getBoundingClientRect();
    return r.right>bounds.right+1||r.left<bounds.left-1||r.bottom>footer.top-8||r.top<bounds.top?[{slide:s.id,element:el.tagName,text:(el.textContent||el.getAttribute('src')).slice(0,90),bottom:Math.round(r.bottom-bounds.top),footer:Math.round(footer.top-bounds.top)}]:[];
   });
  })
 }));
 if(result.slides!==12||result.images.some(i=>!i.loaded)||result.overflow.length) throw new Error(JSON.stringify(result));
 await page.pdf({path:path.join(root,'entregaveis/Pitch_Final_ENADE_M3.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true});
 await fs.mkdir(path.join(root,'evidencias/p3'),{recursive:true});
 await fs.writeFile(path.join(root,'evidencias/p3/layout-pitch.json'),JSON.stringify({resultado:'PASS',navegador:browser.version(),...result},null,2)+'\n');
 console.log(JSON.stringify({resultado:'PASS',...result}));
} finally {await browser.close();}

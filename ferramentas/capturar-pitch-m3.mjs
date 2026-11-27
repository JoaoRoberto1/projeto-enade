import path from 'node:path';
import fs from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(import.meta.url);
const {chromium}=require(path.resolve(root,process.env.PLAYWRIGHT_MODULE||'.git/local-preparacao/qa-p2/node_modules/playwright'));
const base=process.env.PROTOTYPE_URL||'http://127.0.0.1:8765';
const dest=path.join(root,'docs/13-pitch-final/assets');await fs.mkdir(dest,{recursive:true});
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
const context=await browser.newContext({viewport:{width:1440,height:1000},locale:'pt-BR',timezoneId:'America/Sao_Paulo'});
const page=await context.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
const route=async r=>{await page.goto(base+'/#/'+r);await page.waitForTimeout(120);};
const capture=async(name,selector='.page')=>{await page.evaluate(()=>window.scrollTo(0,0));await page.locator('#toast').evaluate(el=>el.className='');await page.locator(selector).screenshot({path:path.join(dest,name+'.png')});};
try {
 await page.goto(base);await page.locator('[data-action="demo"][data-id="u-student"]').click();
 await route('configurar');await capture('aluno-configurar');
 await route('resultado/demo-u-student-1');await capture('aluno-resultado','.score-hero');
 await page.locator('[data-action="logout"]').click();await page.locator('[data-action="demo"][data-id="u-teacher"]').click();
 await route('revisao');await capture('professor-alunos');
 await route('acompanhamento/u-student?tentativa=demo-u-student-1');
 await page.locator('#student-feedback textarea').fill('Ana, você teve bom desempenho em requisitos e segurança. Revise preservação de versões em Banco de Dados e responda todos os itens no próximo simulado.');
 await capture('professor-feedback','.review-detail');
 await page.getByRole('button',{name:'Enviar feedback'}).click();
 await page.locator('[data-action="logout"]').click();await page.locator('[data-action="demo"][data-id="u-student"]').click();
 await route('resultado/demo-u-student-1');await capture('aluno-orientacao','.guidance-history');
 if(errors.length)throw new Error(errors.join('\n'));
 console.log(JSON.stringify({resultado:'PASS',capturas:5,browser:browser.version(),natureza:'Capturas reais em contexto isolado, com dados fictícios; não altera a sessão do grupo.'}));
} finally {await browser.close();}

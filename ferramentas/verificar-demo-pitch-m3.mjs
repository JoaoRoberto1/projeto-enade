// Confere apenas o percurso apresentado no pitch, em sessão isolada de dados fictícios.
import path from 'node:path';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import {fileURLToPath} from 'node:url';
import {createRequire} from 'node:module';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const require=createRequire(import.meta.url);
const {chromium}=require(path.resolve(root,process.env.PLAYWRIGHT_MODULE||'.git/local-preparacao/qa-p2/node_modules/playwright'));
const base=process.env.PROTOTYPE_URL||'https://trilha-enade-p2-joao-vinicius.aloftwalrus8.chatgpt.site';
const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe'});
const context=await browser.newContext({viewport:{width:1440,height:1000},locale:'pt-BR',timezoneId:'America/Sao_Paulo'});
const page=await context.newPage();page.setDefaultTimeout(15000);
const report={data_contexto:'2026-11-27',url:base,natureza:'Verificação automatizada do percurso do pitch em contexto isolado; não comprova ensaio humano nem tempo de apresentação.',verificacoes:[]};
const errors=[];page.on('pageerror',e=>errors.push(e.message));
const pass=label=>report.verificacoes.push({verificacao:label,resultado:'PASS'});
const feedback='Ana, você aplicou corretamente a chave estrangeira. No próximo estudo, pratique preservação de versões e compare seus resultados.';
try {
 const response=await page.goto(base);assert.equal(response.status(),200);pass('Protótipo público respondeu HTTP 200');
 await page.locator('[data-action="demo"][data-id="u-student"]').click();
 await page.getByRole('link',{name:'Simulados',exact:true}).click();
 await page.locator('[name="course"]').selectOption('Análise e Desenvolvimento de Sistemas');
 await page.locator('[name="discipline"]').selectOption('Banco de Dados');
 await page.locator('[name="year"]').selectOption('2026');
 await page.locator('[name="count"]').fill('1');await page.locator('[name="minutes"]').fill('2');
 await page.getByRole('button',{name:'Iniciar simulado',exact:true}).click();
 await page.getByRole('heading',{name:'Integridade entre respostas e questões'}).waitFor();pass('Configuração do roteiro seleciona Q002');
 await page.getByRole('radio',{name:/Uma chave estrangeira/}).check();
 await page.getByRole('button',{name:'Salvar resposta',exact:true}).click();
 await page.getByRole('button',{name:'Finalizar simulado',exact:true}).click();
 await page.getByRole('button',{name:'Finalizar e ver resultado',exact:true}).click();
 await page.locator('.score-circle').getByText('100,00%',{exact:true}).waitFor();
 await page.locator('details').first().locator('summary').click();
 await page.getByText('A chave estrangeira expressa uma referência entre tabelas', {exact:false}).waitFor();
 pass('Encerramento com 1/1 acerto, comentário e resultado de 100%');
 const attemptId=page.url().split('/resultado/')[1];assert(attemptId);
 await page.locator('[data-action="logout"]').click();await page.locator('[data-action="demo"][data-id="u-teacher"]').click();
 await page.getByRole('link',{name:'Revisão pedagógica',exact:true}).click();
 await page.locator('a[href="#/acompanhamento/u-student"]').click();
 await page.locator('[name="attempt"]').selectOption(attemptId);await page.getByRole('button',{name:'Consultar simulado',exact:true}).click();
 await page.waitForTimeout(150); // aguarda o render acionado pelo hashchange
 await page.waitForFunction(id=>document.querySelector('#student-feedback')?.dataset.attempt===id,attemptId);
 await page.locator('#student-feedback textarea').fill(feedback);await page.getByRole('button',{name:'Enviar feedback',exact:true}).click();
 await page.getByText(feedback,{exact:true}).waitFor();pass('Professor consulta a mesma tentativa e registra feedback');
 await page.locator('[data-action="logout"]').click();await page.locator('[data-action="demo"][data-id="u-student"]').click();
 await page.getByRole('link',{name:'Meu desempenho',exact:true}).click();await page.getByText(feedback,{exact:true}).waitFor();pass('Estudante recebe a orientação em Meu desempenho');
 assert.deepEqual(errors,[]);pass('Sem erros JavaScript no percurso');report.resultado='PASS';
} catch(e) {report.resultado='FAIL';report.erro=e.message;report.diagnostico=await page.evaluate(()=>({url:location.href,conteudo:document.querySelector('main')?.innerText?.slice(-1800),feedbacks:JSON.parse(localStorage.getItem('trilha-enade-p2-v1')||'{}').feedbacks?.length}));throw e;}
finally {await fs.mkdir(path.join(root,'evidencias/p3'),{recursive:true});await fs.writeFile(path.join(root,'evidencias/p3/demo-pitch.json'),JSON.stringify(report,null,2)+'\n');await browser.close();console.log(JSON.stringify(report));}

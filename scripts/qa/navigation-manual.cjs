const fs=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const OUT=path.join(process.cwd(),'resultados-qa-navegacion');
const failures=[],checks=[];
const record=(name,pass,detail='')=>{checks.push({name,pass,detail});if(!pass)failures.push(name+(detail?': '+detail:''));};
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const browser=await chromium.launch({headless:true});
 try{
  for(const width of [360,1366]){
   const page=await browser.newPage({viewport:{width,height:900}});
   const errors=[];page.on('pageerror',e=>errors.push(e.message));
   const response=await page.goto('http://127.0.0.1:4173/index.html',{waitUntil:'networkidle',timeout:60000});
   record('index HTTP '+width,response?.status()===200,String(response?.status()));
   await page.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
   const toc=await page.locator('#manual-toc .toc-group').count();
   const links=await page.locator('#manual-toc a[href]').count();
   const warnings=await page.locator('#manual-toc .toc-load-warning').count();
   record('TOC carga 10 módulos '+width,toc===10,'grupos='+toc);
   record('TOC enlaces generados '+width,links>=10,'enlaces='+links);
   record('TOC sin avisos de carga '+width,warnings===0,'avisos='+warnings);
   if(width<=850){
    const toggle=page.locator('#manual-nav-toggle');
    await toggle.click();
    record('Menú móvil abre y expone estado ARIA',await toggle.getAttribute('aria-expanded')==='true'&&await page.locator('#manual-sidebar').getAttribute('aria-hidden')==='false');
    record('Foco inicial entra al menú',await page.evaluate(()=>document.activeElement?.closest('#manual-sidebar')!==null));
    const first=page.locator('#manual-sidebar a[href]').first(),last=page.locator('#manual-sidebar a[href]').last();
    await last.focus();await page.keyboard.press('Tab');
    record('Tab envuelve al primer enlace',await first.evaluate(el=>el===document.activeElement));
    await first.focus();await page.keyboard.press('Shift+Tab');
    record('Shift+Tab envuelve al último enlace',await last.evaluate(el=>el===document.activeElement));
    await page.keyboard.press('Escape');
    record('Escape cierra y restaura foco',await toggle.getAttribute('aria-expanded')==='false'&&await toggle.evaluate(el=>el===document.activeElement));
    await toggle.click();
    const firstModuleLink=page.locator('#manual-toc a[href*="modulo1.html#"]').first();
    const href=await firstModuleLink.getAttribute('href');
    await firstModuleLink.click();
    await page.waitForURL('**/modulos/modulo1.html#tema-m1-1',{timeout:15000}).catch(()=>{});
    await page.waitForTimeout(300);
    const deep=await page.evaluate(()=>{const button=document.querySelector('#tema-m1-1');const panel=button?.nextElementSibling;return {url:location.pathname+location.hash,buttonFound:!!button,expanded:button?.getAttribute('aria-expanded')==='true',panelOpen:panel?.style.display==='block'};});
    record('Enlace profundo abre M1 y conserva hash',deep.url.endsWith('/modulos/modulo1.html#tema-m1-1'),deep.url+' / '+href);
    record('Enlace profundo expande acordeón',deep.buttonFound&&deep.expanded&&deep.panelOpen);
    record('Enlace profundo marca ubicación activa',await page.locator('#manual-toc a[aria-current="location"]').count()===1);
    const back=page.locator('a[href="../index.html"]').first();
    record('Módulo ofrece retorno al índice',await back.count()>0);
    const secondAccordion=page.locator('.accordion').nth(1);
    await secondAccordion.focus();await page.keyboard.press('Enter');
    record('Enter abre acordeón',await secondAccordion.getAttribute('aria-expanded')==='true');
    await page.keyboard.press('Space');
    record('Espacio cierra acordeón',await secondAccordion.getAttribute('aria-expanded')==='false');
    await back.click();await page.waitForURL('**/index.html',{timeout:15000});
    record('Retorno al índice funciona',new URL(page.url()).pathname.endsWith('/index.html'));
   }
   record('Sin excepciones JS '+width,errors.length===0,errors.join(' | '));
   await page.screenshot({path:path.join(OUT,'index-'+width+'.png'),fullPage:true});
   await page.close();
  }
  const routePage=await browser.newPage({viewport:{width:390,height:844}});
  const routeErrors=[];routePage.on('pageerror',e=>routeErrors.push(e.message));
  for(let number=1;number<=10;number++){
   const response=await routePage.goto('http://127.0.0.1:4173/modulos/modulo'+number+'.html#tema-m'+number+'-1',{waitUntil:'networkidle',timeout:60000});
   await routePage.waitForFunction(n=>{const b=document.querySelector('#tema-m'+n+'-1');return !!b&&b.getAttribute('aria-expanded')==='true';},number,{timeout:30000});
   const state=await routePage.evaluate(n=>{const b=document.querySelector('#tema-m'+n+'-1');const p=b?.nextElementSibling;return {button:!!b,expanded:b?.getAttribute('aria-expanded')==='true',panel:p?.style.display==='block',url:location.pathname+location.hash};},number);
   record('Deep link M'+number+' HTTP',response?.status()===200,String(response?.status()));
   record('Deep link M'+number+' abre acordeón y conserva hash',state.button&&state.expanded&&state.panel&&state.url.endsWith('/modulos/modulo'+number+'.html#tema-m'+number+'-1'),state.url);
   await routePage.screenshot({path:path.join(OUT,'deep-link-m'+number+'-390.png'),fullPage:true});
  }
  record('Sin excepciones JS en enlaces profundos M1–M10',routeErrors.length===0,routeErrors.join(' | '));
  await routePage.close();
  const deepPage=await browser.newPage({viewport:{width:390,height:844}});
  const deepResponse=await deepPage.goto('http://127.0.0.1:4173/modulos/modulo3.html#tema-m3-1',{waitUntil:'networkidle',timeout:60000});
  await deepPage.waitForTimeout(500);
  const state=await deepPage.evaluate(()=>{const button=document.querySelector('#tema-m3-1');const panel=button?.nextElementSibling;return {ready:document.readyState==='complete',buttonFound:!!button,expanded:button?.getAttribute('aria-expanded')==='true',panelOpen:panel?.style.display==='block'};});
  record('Acceso directo M3 HTTP',deepResponse?.status()===200,String(deepResponse?.status()));
  record('Acceso directo M3 expande sección',state.ready&&state.buttonFound&&state.expanded&&state.panelOpen);
  await deepPage.screenshot({path:path.join(OUT,'deep-link-m3-390.png'),fullPage:true});
  await deepPage.close();
 }finally{await browser.close();}
 const report={generatedAt:new Date().toISOString(),browser:'Chromium + Playwright',checks:checks.length,passed:checks.filter(x=>x.pass).length,failed:failures.length,status:failures.length?'FAIL':'PASS',failures,results:checks};
 fs.writeFileSync(path.join(OUT,'report.json'),JSON.stringify(report,null,2));
 fs.writeFileSync(path.join(OUT,'report.md'),['# QA de navegación y teclado','',`- Resultado: **${report.status}**`,`- Comprobaciones: ${report.passed}/${report.checks}`,'','## Resultados',...checks.map(x=>'- '+(x.pass?'PASS':'FAIL')+' — '+x.name+(x.detail?' ('+x.detail+')':'')),'','## Límites','- Smoke test automatizado; no sustituye evaluación manual con lector de pantalla ni auditoría WCAG.'].join('\n')+'\n');
 console.log('NAVEGACIÓN '+report.status+': '+report.passed+'/'+report.checks);
 if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const OUTPUT = path.join(process.cwd(), 'resultados-qa-m2');
const WIDTHS = [320, 360, 390, 430, 768, 850, 1024, 1440];
const EXPECTED_IMAGE_COUNT = 15, EXPECTED_ACCORDION_COUNT = 1;
const failures = [], results = [];
(async () => {
 fs.mkdirSync(OUTPUT,{recursive:true}); const browser=await chromium.launch({headless:true});
 try { for(const width of WIDTHS) {
  const page=await browser.newPage({viewport:{width,height:900},deviceScaleFactor:1}),pageErrors=[],consoleErrors=[];
  page.on('pageerror',e=>pageErrors.push(e.message)); page.on('console',m=>{if(m.type()==='error')consoleErrors.push(m.text())});
  try {
   const response=await page.goto('http://127.0.0.1:4173/modulos/modulo2.html',{waitUntil:'networkidle',timeout:60000});
   if(response?.status()!==200)failures.push(width+'px: HTTP '+response?.status());
   const accordions=page.locator('.accordion'); for(let i=0;i<await accordions.count();i++)if(await accordions.nth(i).getAttribute('aria-expanded')!=='true')await accordions.nth(i).click();
   await page.evaluate(async()=>{const imgs=Array.from(document.images);imgs.forEach(x=>{x.loading='eager';x.decoding='sync'});await Promise.all(imgs.map(x=>x.decode().catch(()=>null)))});
   const m=await page.evaluate(()=>{
    const imgs=Array.from(document.images).map(x=>{const r=x.getBoundingClientRect();return{src:x.getAttribute('src'),loaded:x.complete&&x.naturalWidth>0,alt:x.getAttribute('alt'),hasAlt:x.hasAttribute('alt'),w:Math.round(r.width),h:Math.round(r.height)}});
    const groups=Array.from(document.querySelectorAll('.m2-models-overview')).map(g=>({count:g.querySelectorAll('img').length,client:g.clientWidth,scroll:g.scrollWidth,images:Array.from(g.querySelectorAll('img')).map(x=>{const r=x.getBoundingClientRect();return{loaded:x.complete&&x.naturalWidth>0,aspect:x.naturalWidth&&r.height?Math.abs((r.width/r.height)/(x.naturalWidth/x.naturalHeight)-1):null}})}));
    const p=document.querySelector('#m2_extension_arnes'),t=p?.innerText||'',dw=Math.max(document.documentElement.scrollWidth,document.body.scrollWidth);
    return{imgs,groups,text:t,figureCount:p?.querySelectorAll('figure img').length||0,extensionPresent:!!p,galleries:document.querySelectorAll('.m2-peripheral-gallery').length,panicTextCount:(document.body.innerText.match(/La integración básica de este periférico/g)||[]).length,headings:Array.from(document.querySelectorAll('.accordion')).map(x=>x.textContent.trim()),accordionCount:document.querySelectorAll('.accordion').length,expanded:document.querySelectorAll('.accordion[aria-expanded="true"]').length,dw,vw:innerWidth}
   });
   if(m.imgs.length!==EXPECTED_IMAGE_COUNT||m.imgs.some(x=>!x.loaded||!x.hasAlt||x.w<=0||x.h<=0))failures.push(width+'px: imágenes M2 incompletas '+m.imgs.length);
   if(m.groups.length!==2||m.groups.some(g=>g.count!==2||g.scroll>g.client+1||g.images.some(x=>!x.loaded||x.aspect===null||x.aspect>0.02))||Math.abs(m.groups[1].images[0].top-m.groups[1].images[1].top)<20)failures.push(width+'px: grupos de modelos incompletos/deformados o distribución fuente incorrecta');
   if(m.extensionPresent||m.imgs.some(x=>(x.src||'').includes('m4_puntos_conexion_arnes.jpg'))||m.text.includes('El tamaño del arnés debe calcularse'))failures.push(width+'px: contenido de extensión de arnés fuera de la sección M2');
   if(m.galleries!==0||m.panicTextCount!==0)failures.push(width+'px: procedimiento completo de periféricos permanece en M2');
   if(m.headings.length!==EXPECTED_ACCORDION_COUNT||!m.headings[0].includes('2.1. Modelos de GPS y sus funciones')||m.accordionCount!==EXPECTED_ACCORDION_COUNT||m.expanded!==EXPECTED_ACCORDION_COUNT)failures.push(width+'px: inicio/orden de acordeones M2 incorrecto');
   if(m.dw>width+1)failures.push(width+'px: overflow '+m.dw+'>'+width);
   if(pageErrors.length||consoleErrors.length)failures.push(width+'px: errores JS/consola '+JSON.stringify({pageErrors,consoleErrors}));
   await page.evaluate(()=>window.scrollTo(0,0));await page.screenshot({path:path.join(OUTPUT,'m2-'+width+'.png'),fullPage:true,animations:'disabled'});
   results.push({width,httpStatus:response?.status(),...m,pageErrors,consoleErrors});
  }catch(e){failures.push(width+'px: '+e.message);results.push({width,error:e.message,pageErrors,consoleErrors})}finally{await page.close()}
 }}finally{await browser.close()}
 const report={generatedAt:new Date().toISOString(),module:'M2 — modelos de GPS y sus funciones',viewportWidths:WIDTHS,executions:results.length,failures:failures.length,status:failures.length?'FAIL':'PASS',failureDetails:failures,results};
 fs.writeFileSync(path.join(OUTPUT,'report.json'),JSON.stringify(report,null,2));console.log('QA M2 '+report.status+': '+results.length+' viewports, '+failures.length+' incidencias.');if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1});

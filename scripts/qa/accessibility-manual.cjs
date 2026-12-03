const fs=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const axe=require('axe-core');
const OUT=path.join(process.cwd(),'resultados-qa-accesibilidad');
const targets=[{name:'index',url:'/index.html',viewports:[390,1366]}];
for(let n=1;n<=10;n++)targets.push({name:'M'+n,url:'/modulos/modulo'+n+'.html',viewports:[390,1366]});
const scans=[],fatal=[];
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const browser=await chromium.launch({headless:true});
 try{
  for(const target of targets){
   for(const width of target.viewports){
    const page=await browser.newPage({viewport:{width,height:900}});
    const errors=[];page.on('pageerror',e=>errors.push(e.message));
    try{
     const response=await page.goto('http://127.0.0.1:4173'+target.url,{waitUntil:'networkidle',timeout:60000});
     if(response?.status()!==200)fatal.push(target.name+'/'+width+': HTTP '+response?.status());
     if(target.name==='index')await page.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
     else{
      const buttons=page.locator('.accordion');
      const count=await buttons.count();
      for(let i=0;i<count;i++){const b=buttons.nth(i);if(await b.getAttribute('aria-expanded')!=='true')await b.click();}
     }
     await page.evaluate(()=>window.scrollTo(0,0));
     await page.waitForTimeout(150);
     const frameInfo=await page.evaluate(()=>{const frames=Array.from(document.querySelectorAll('iframe'));return {iframeCount:frames.length,iframesMissingTitle:frames.filter(f=>!f.title.trim()).map(f=>({src:f.getAttribute('src'),html:f.outerHTML.slice(0,180)}))};});
     if(frameInfo.iframesMissingTitle.length)fatal.push(target.name+'/'+width+': '+frameInfo.iframesMissingTitle.length+' iframes sin title');
     await page.addScriptTag({content:axe.source});
     const results=await page.evaluate(async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','best-practice']}}));
     const tableContrastChecks=await page.evaluate(()=>{
      const parse=color=>{const m=color.match(/rgba?\\(([^)]+)\\)/);if(!m)return null;const p=m[1].split(',').map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
      const opaqueBackground=el=>{for(let node=el;node;node=node.parentElement){const c=parse(getComputedStyle(node).backgroundColor);if(c&&c.a>=0.98)return c;}return {r:255,g:255,b:255,a:1};};
      const luminance=c=>{const f=v=>{v/=255;return v<=0.04045?v/12.92:Math.pow((v+0.055)/1.055,2.4);};return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b);};
      return Array.from(document.querySelectorAll('.table-scroll .control-table th,.table-scroll .control-table td')).map(cell=>{const fg=parse(getComputedStyle(cell).color),bg=opaqueBackground(cell);if(!fg)return {text:(cell.innerText||'').trim(),ratio:0,foreground:getComputedStyle(cell).color,background:bg};const a=luminance(fg),b=luminance(bg);return {text:(cell.innerText||'').trim().slice(0,100),foreground:getComputedStyle(cell).color,background:'rgb('+bg.r+', '+bg.g+', '+bg.b+')',ratio:Number(((Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)).toFixed(2))};});
     });
     if(target.name==='M8'||target.name==='M10'){
      const expected=target.name==='M8'?18:10;
      if(tableContrastChecks.length!==expected)fatal.push(target.name+'/'+width+': celdas de tabla esperadas '+expected+', encontradas '+tableContrastChecks.length);
      const low=tableContrastChecks.filter(c=>c.ratio<4.5);
      if(low.length)fatal.push(target.name+'/'+width+': contraste de tabla inferior a 4.5:1 '+JSON.stringify(low));
     }
     const violations=results.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,helpUrl:v.helpUrl,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary||'',html:n.html}))}));
     const counts={critical:0,serious:0,moderate:0,minor:0};
     for(const v of violations)counts[v.impact]=(counts[v.impact]||0)+1;
     for(const v of violations.filter(v=>v.impact==='critical'||v.impact==='serious'))fatal.push(target.name+'/'+width+': '+v.id+' ('+v.impact+') x'+v.nodes.length);
     scans.push({page:target.name,url:target.url,viewport:{width,height:900},httpStatus:response?.status(),violations:violations.length,counts,violationDetails:violations,iframeCount:frameInfo.iframeCount,iframesMissingTitle:frameInfo.iframesMissingTitle,tableContrastChecks,incomplete:results.incomplete.length,incompleteRules:results.incomplete.map(x=>({id:x.id,impact:x.impact,nodes:x.nodes.map(n=>({target:n.target,summary:n.failureSummary||'',html:n.html}))})),passes:results.passes.length,pageErrors:errors});
     await page.screenshot({path:path.join(OUT,target.name+'-'+width+'.png'),fullPage:true,animations:'disabled'});
    }catch(e){fatal.push(target.name+'/'+width+': '+e.message);scans.push({page:target.name,viewport:{width,height:900},error:e.message,pageErrors:errors});}
    finally{await page.close();}
   }
  }
 }finally{await browser.close();}
 const total=scans.reduce((n,s)=>n+(s.violations||0),0);
 const report={generatedAt:new Date().toISOString(),engine:'Chromium + axe-core',pages:targets.length,scans:scans.length,totalViolations:total,fatalFindings:fatal.length,status:fatal.length?'FAIL':'REVIEW',fatal,scans};
 fs.writeFileSync(path.join(OUT,'report.json'),JSON.stringify(report,null,2));
 const rows=scans.map(s=>'| '+s.page+' | '+(s.viewport?.width||'-')+' | '+(s.httpStatus??'-')+' | '+(s.violations??'-')+' | '+(s.counts?.critical||0)+' | '+(s.counts?.serious||0)+' | '+(s.counts?.moderate||0)+' | '+(s.counts?.minor||0)+' | '+(s.incomplete??'-')+' |');
 const md=['# Auditoría automatizada de accesibilidad','', '- Motor: '+report.engine,'- Cobertura: '+report.pages+' páginas × 2 viewports = '+report.scans+' escaneos','- Resultado: **'+report.status+'** (REVIEW requiere analizar moderados/menores e incomplete)','- Violaciones axe-core: '+report.totalViolations,'- Hallazgos críticos/bloqueantes: '+report.fatalFindings,'','| Página | Ancho | HTTP | Violaciones | Críticas | Serias | Moderadas | Menores | Incomplete |','|---|---:|---:|---:|---:|---:|---:|---:|---:|',...rows,'','## Contraste manual de tablas M8/M10','- Se inspecciona el color computado de texto y el fondo opaco efectivo de cada celda, incluso cuando la región tiene scroll horizontal. Umbral aplicado: 4.5:1.','- Las comprobaciones se incluyen en report.json y las celdas por debajo del umbral fallan el job.','''','## Hallazgos críticos/serios',...(fatal.length?fatal.map(x=>'- '+x):['- Ninguno detectado por los criterios automáticos.']),'','## Límites','- axe-core no evalúa de forma completa calidad de contenido alternativo, experiencia real de lector de pantalla, usabilidad cognitiva ni todos los requisitos WCAG.','- Revisar manualmente todos los elementos incomplete y las violaciones moderadas/menores antes de cerrar accesibilidad.'].join('\n')+'\n';
 fs.writeFileSync(path.join(OUT,'report.md'),md);
 console.log('AXE '+report.status+': '+report.scans+' escaneos, '+report.totalViolations+' violaciones, '+fatal.length+' críticas/serias.');
 if(fatal.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});
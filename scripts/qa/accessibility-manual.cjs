const fs=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const axe=require('axe-core');
const OUT=path.join(process.cwd(),'resultados-qa-accesibilidad');
const targets=[{name:'index',url:'/index.html',viewports:[390,1366]},{name:'editorial-mockup',url:'/documentos/gestion/mockups/Mockup_Editorial_M1-M12.html',viewports:[390,1366]}];
for(let n=1;n<=12;n++)targets.push({name:'M'+n,url:'/modulos/modulo'+n+'.html',viewports:[390,1366]});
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
     const contrastChecks=await page.evaluate(()=>{
      const parse=color=>{const m=color.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(Number);return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
      const opaqueBackground=el=>{for(let node=el;node;node=node.parentElement){const c=parse(getComputedStyle(node).backgroundColor);if(c&&c.a>=0.98)return c;}return {r:255,g:255,b:255,a:1};};
      const luminance=c=>{const f=v=>{v/=255;return v<=0.04045?v/12.92:Math.pow((v+0.055)/1.055,2.4);};return 0.2126*f(c.r)+0.7152*f(c.g)+0.0722*f(c.b);};
      const measure=el=>{const fg=parse(getComputedStyle(el).color),bg=opaqueBackground(el),r=el.getBoundingClientRect(),hit=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2),centerCovered=!!hit&&!(el===hit||el.contains(hit));if(!fg)return {text:(el.innerText||'').trim().slice(0,100),ratio:0,foreground:getComputedStyle(el).color,background:bg,centerCovered};const a=luminance(fg),b=luminance(bg);return {text:(el.innerText||'').trim().slice(0,100),foreground:getComputedStyle(el).color,background:'rgb('+bg.r+', '+bg.g+', '+bg.b+')',ratio:Number(((Math.max(a,b)+0.05)/(Math.min(a,b)+0.05)).toFixed(2)),centerCovered};};
      return {
       tableCells:Array.from(document.querySelectorAll('.table-scroll .control-table th,.table-scroll .control-table td')).map(measure),
       imageCaptions:Array.from(document.querySelectorAll('.image-caption')).map(measure)
      };
     });
     const tableContrastChecks=contrastChecks.tableCells;
     const imageCaptionContrastChecks=contrastChecks.imageCaptions;
     if(target.name==='M2'){
      if(imageCaptionContrastChecks.length!==2)fatal.push('M2/'+width+': se esperaban 2 leyendas, encontradas '+imageCaptionContrastChecks.length);
      const low=imageCaptionContrastChecks.filter(c=>c.ratio<4.5||c.centerCovered);
      if(low.length)fatal.push('M2/'+width+': leyenda con contraste bajo o centro cubierto '+JSON.stringify(low));
     }
     if(target.name==='M8'||target.name==='M12'){
      // M10 utiliza tres acordeones y no contiene tablas; no exigir celdas de tabla inexistentes.
      if(target.name==='M8'){
       const expected=44;
       if(tableContrastChecks.length!==expected)fatal.push(target.name+'/'+width+': celdas de tabla esperadas '+expected+', encontradas '+tableContrastChecks.length);
      }
      const low=tableContrastChecks.filter(c=>c.ratio<4.5);
      const uncertain=tableContrastChecks.filter(c=>c.centerCovered);
      if(low.length)fatal.push(target.name+'/'+width+': contraste de tabla inferior a 4.5:1 '+JSON.stringify(low));
      if(uncertain.length)fatal.push(target.name+'/'+width+': celdas cubiertas por otro elemento '+JSON.stringify(uncertain));
     }
     const violations=results.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,helpUrl:v.helpUrl,nodes:v.nodes.map(n=>({target:n.target,summary:n.failureSummary||'',html:n.html}))}));
     const counts={critical:0,serious:0,moderate:0,minor:0};
     for(const v of violations)counts[v.impact]=(counts[v.impact]||0)+1;
     for(const v of violations.filter(v=>v.impact==='critical'||v.impact==='serious'))fatal.push(target.name+'/'+width+': '+v.id+' ('+v.impact+') x'+v.nodes.length);
     scans.push({page:target.name,url:target.url,viewport:{width,height:900},httpStatus:response?.status(),violations:violations.length,counts,violationDetails:violations,iframeCount:frameInfo.iframeCount,iframesMissingTitle:frameInfo.iframesMissingTitle,tableContrastChecks,imageCaptionContrastChecks,incomplete:results.incomplete.length,incompleteRules:results.incomplete.map(x=>({id:x.id,impact:x.impact,nodes:x.nodes.map(n=>({target:n.target,summary:n.failureSummary||'',html:n.html}))})),passes:results.passes.length,pageErrors:errors});
     await page.screenshot({path:path.join(OUT,target.name+'-'+width+'.png'),fullPage:true,animations:'disabled'});
    }catch(e){fatal.push(target.name+'/'+width+': '+e.message);scans.push({page:target.name,viewport:{width,height:900},error:e.message,pageErrors:errors});}
    finally{await page.close();}
   }
  }
 }finally{await browser.close();}
 const total=scans.reduce((n,s)=>n+(s.violations||0),0);
 const report={generatedAt:new Date().toISOString(),engine:'Chromium + axe-core',pages:targets.length,scans:scans.length,totalViolations:total,fatalFindings:fatal.length,status:fatal.length?'FAIL':'REVIEW',fatal,scans};
 fs.writeFileSync(path.join(OUT,'report.json'),JSON.stringify(report,null,2));
 const incompleteByRule=new Map();
 for(const scan of scans){
  for(const rule of scan.incompleteRules||[]){
   const entry=incompleteByRule.get(rule.id)||{pages:new Set(),widths:new Set(),nodes:0};
   entry.pages.add(scan.page);
   entry.widths.add(scan.viewport?.width||'-');
   entry.nodes+=rule.nodes?.length||0;
   incompleteByRule.set(rule.id,entry);
  }
 }
 const incompleteSummary=[...incompleteByRule.entries()].sort((a,b)=>a[0].localeCompare(b[0])).map(([id,value])=>({id,pages:[...value.pages].sort(),widths:[...value.widths].sort((a,b)=>a-b),nodes:value.nodes}));
 const rows=scans.map(s=>'| '+s.page+' | '+(s.viewport?.width||'-')+' | '+(s.httpStatus??'-')+' | '+(s.violations??'-')+' | '+(s.counts?.critical||0)+' | '+(s.counts?.serious||0)+' | '+(s.counts?.moderate||0)+' | '+(s.counts?.minor||0)+' | '+(s.incomplete??'-')+' |');
 const md=['# Auditoría automatizada de accesibilidad','', '- Motor: '+report.engine,'- Cobertura: '+report.pages+' páginas × 2 viewports = '+report.scans.length+' escaneos','- Resultado: **'+report.status+'** (REVIEW requiere analizar moderados/menores e incomplete)','- Violaciones axe-core: '+report.totalViolations,'- Hallazgos críticos/bloqueantes: '+report.fatalFindings,'','| Página | Ancho | HTTP | Violaciones | Críticas | Serias | Moderadas | Menores | Incomplete |','|---|---:|---:|---:|---:|---:|---:|---:|---:|',...rows,'','## Reglas incomplete para revisión manual',...(incompleteSummary.length?incompleteSummary.map(x=>'- '+x.id+': '+x.pages.join(', ')+'; anchos '+x.widths.join('/')+' px; '+x.nodes+' nodos'):['- Ninguna']),'','## Comprobación de contraste computado M2/M8/M10/M12','- Se inspecciona el color computado de texto y fondo opaco de las celdas M8/M10/M12 y las leyendas M2. Umbral aplicado: 4.5:1; se registra si el centro está cubierto por otro elemento.','- Las comprobaciones se incluyen en report.json y las celdas por debajo del umbral fallan el job.','','## Hallazgos críticos/serios',...(fatal.length?fatal.map(x=>'- '+x):['- Ninguno detectado por los criterios automáticos.']),'','## Límites','- axe-core no evalúa de forma completa calidad de contenido alternativo, experiencia real de lector de pantalla, usabilidad cognitiva ni todos los requisitos WCAG.','- Revisar manualmente todos los elementos incomplete y las violaciones moderadas/menores antes de cerrar accesibilidad.'].join('\n')+'\n';
 fs.writeFileSync(path.join(OUT,'report.md'),md);
 console.log('AXE '+report.status+': '+report.scans.length+' escaneos, '+report.totalViolations+' violaciones, '+fatal.length+' críticas/serias.');
 console.log('AXE INCOMPLETE: '+JSON.stringify(incompleteSummary));
 if(fatal.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});
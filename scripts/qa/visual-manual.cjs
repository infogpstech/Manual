const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const ROOT = process.cwd();
const MOCKUPS = path.join(ROOT, 'documentos/gestion/mockups');
const OUTPUT = path.join(ROOT, 'resultados-qa-visual');
const VIEWPORTS = [{name:'mobile-360',width:360,height:800},{name:'mobile-390',width:390,height:844},{name:'tablet-768',width:768,height:1024},{name:'desktop-1366',width:1366,height:900}];
const PRODUCTION_WIDTHS = [320,360,390,430,768,850,1024,1440];
const MODULES = Array.from({length:10}, (_,i) => 'mockup_editorial_m'+(i+1)+'.html');
const results=[]; const failures=[];
(async()=>{
 fs.mkdirSync(OUTPUT,{recursive:true});
 const browser=await chromium.launch({headless:true});
 try {
  for(const file of MODULES){
   if(!fs.existsSync(path.join(MOCKUPS,file))){failures.push(file+': archivo inexistente');continue;}
   for(const vp of VIEWPORTS){
    const page=await browser.newPage({viewport:{width:vp.width,height:vp.height},deviceScaleFactor:1});
    const pageErrors=[],localFailures=[],consoleErrors=[],consoleErrorDetails=[];
    page.on('pageerror',e=>pageErrors.push(e.message));
    page.on('console',m=>{if(m.type()==='error'){const location=m.location();consoleErrors.push(m.text());consoleErrorDetails.push({type:m.type(),text:m.text(),url:location.url||null,lineNumber:location.lineNumber??null,columnNumber:location.columnNumber??null});}});
    page.on('requestfailed',r=>{const url=r.url(),error=r.failure()?.errorText||'failed';let decodedUrl=url;try{decodedUrl=decodeURIComponent(url)}catch{}const expectedPdfAbort=/\.pdf(?:$|[?#])/i.test(decodedUrl)&&/ERR_ABORTED/i.test(error);if(url.startsWith('http://127.0.0.1:4173/')&&!expectedPdfAbort)localFailures.push(url+': '+error);});
    page.on('response',r=>{if(/\.pdf(?:$|[?#])/i.test(r.url())&&r.url().startsWith('http://127.0.0.1:4173/')&&r.status()>=400)localFailures.push(r.url()+': HTTP '+r.status());});
    let status=null;
    try {
     const response=await page.goto('http://127.0.0.1:4173/documentos/gestion/mockups/'+file,{waitUntil:'networkidle',timeout:30000});
     status=response?.status()??null;
     const metrics=await page.evaluate(()=>{const d=document.documentElement,b=document.body;const imgs=Array.from(document.images).map(i=>({src:i.getAttribute('src')||'',loaded:i.complete&&i.naturalWidth>0,alt:i.getAttribute('alt'),decorative:i.getAttribute('aria-hidden')==='true'||i.getAttribute('role')==='presentation'}));const f=document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])');const warningBoxes=Array.from(document.querySelectorAll('.warning-box')).map(box=>{const icon=box.querySelector('.warning-icon'),body=box.querySelector(':scope > div'),br=box.getBoundingClientRect(),ir=icon?.getBoundingClientRect(),tr=body?.getBoundingClientRect();return {iconLoaded:!!icon&&icon.complete&&icon.naturalWidth>0,iconWidth:Math.round(ir?.width||0),iconHeight:Math.round(ir?.height||0),iconLeft:Math.round(ir?.left||0),textLeft:Math.round(tr?.left||0),boxLeft:Math.round(br.left),boxRight:Math.round(br.right),textAlign:body?getComputedStyle(body).textAlign:'',paragraphAlign:body?.querySelector('p')?getComputedStyle(body.querySelector('p')).textAlign:''};});const stepLayouts=Array.from(document.querySelectorAll('.step')).map(el=>{const r=el.getBoundingClientRect();return {display:getComputedStyle(el).display,width:Math.round(r.width),left:Math.round(r.left),right:Math.round(r.right),imageCount:el.querySelectorAll('img').length,paragraphCount:el.querySelectorAll(':scope > p').length};});const centeredMedia=Array.from(document.querySelectorAll('.media img,.document img')).filter(img=>!img.classList.contains('remote-control-icon')&&!img.classList.contains('warning-icon')).map(img=>{const r=img.getBoundingClientRect(),p=img.parentElement.getBoundingClientRect();return {src:img.getAttribute('src')||'',left:Math.round(r.left),right:Math.round(r.right),parentLeft:Math.round(p.left),parentRight:Math.round(p.right),centerDelta:Math.abs((r.left+r.right)/2-(p.left+p.right)/2)};});return {title:document.title,viewportWidth:innerWidth,documentWidth:Math.max(d.scrollWidth,b?.scrollWidth||0),horizontalOverflow:Math.max(d.scrollWidth,b?.scrollWidth||0)>innerWidth+1,imageCount:imgs.length,brokenImages:imgs.filter(i=>!i.loaded),missingAlt:imgs.filter(i=>i.alt===null||(!i.alt.trim()&&!i.decorative)),focusableCount:f.length,bodyHeight:b?.scrollHeight||0,warningBoxes,stepLayouts,centeredMedia,overflowingElements:Array.from(document.querySelectorAll('body *')).map(el=>{const r=el.getBoundingClientRect();return {tag:el.tagName.toLowerCase(),className:typeof el.className==='string'?el.className:'',id:el.id||'',left:Math.round(r.left),right:Math.round(r.right),width:Math.round(r.width),text:(el.innerText||'').trim().slice(0,70)};}).filter(e=>e.right>innerWidth+1||e.left< -1).sort((a,b)=>b.right-a.right).slice(0,12)};});
     const shot=file.replace('.html','')+'-'+vp.name+'.png';
     await page.screenshot({path:path.join(OUTPUT,shot),fullPage:true,animations:'disabled'});
     if(status!==200)failures.push(file+'/'+vp.name+': HTTP '+status);
     if(metrics.horizontalOverflow)failures.push(file+'/'+vp.name+': overflow horizontal '+metrics.documentWidth+'>'+metrics.viewportWidth);
     if(metrics.brokenImages.length)failures.push(file+'/'+vp.name+': '+metrics.brokenImages.length+' imágenes rotas');
     if(metrics.missingAlt.length)failures.push(file+'/'+vp.name+': '+metrics.missingAlt.length+' imágenes sin alt');
     if(file==='mockup_editorial_m5.html'){
      const diagram=page.locator('img[src*="m5_cable_coaxial_fibra_optica.webp"]');
      if(await diagram.count()!==1)failures.push(file+'/'+vp.name+': falta el diagrama coaxial/fibra');
      else if(!await diagram.evaluate(img=>img.complete&&img.naturalWidth>0&&!!img.alt.trim()&&!!img.closest('figure')?.querySelector('figcaption')))failures.push(file+'/'+vp.name+': diagrama coaxial/fibra no carga o carece de alt/pie');
     }
     if(file==='mockup_editorial_m8.html'||file==='mockup_editorial_m10.html'){
      const hint=page.locator('.table-scroll-hint');
      if(vp.width<=700){if(await hint.count()!==1||!await hint.isVisible()||!(await hint.innerText()).includes('Desliza'))failures.push(file+'/'+vp.name+': falta indicación móvil de tabla desplazable');}
      else if(await hint.count()&&await hint.isVisible())failures.push(file+'/'+vp.name+': indicación móvil visible en escritorio');
     }
     if(file==='mockup_editorial_m3.html'){
      if(metrics.imageCount!==36)failures.push(file+'/'+vp.name+': se esperaban 36 imágenes fuente, hay '+metrics.imageCount);
      if(metrics.warningBoxes.length!==3)failures.push(file+'/'+vp.name+': se esperaban 3 avisos, hay '+metrics.warningBoxes.length);
      if(metrics.warningBoxes.some(w=>!w.iconLoaded||w.iconWidth!==34||w.iconHeight!==34||w.textLeft<w.iconLeft+34||w.paragraphAlign!=='left'))failures.push(file+'/'+vp.name+': icono/alineación de aviso incorrectos '+JSON.stringify(metrics.warningBoxes));
      if(metrics.centeredMedia.some(m=>m.centerDelta>3))failures.push(file+'/'+vp.name+': imagen o documento no centrado '+JSON.stringify(metrics.centeredMedia.filter(m=>m.centerDelta>3).slice(0,4)));
      if(metrics.stepLayouts.some(x=>x.width<=0||x.right>vp.width+1))failures.push(file+'/'+vp.name+': tarjeta de procedimiento fuera del viewport');
     }
     if(pageErrors.length)failures.push(file+'/'+vp.name+': errores JS '+pageErrors.join(' | '));
     if(localFailures.length)failures.push(file+'/'+vp.name+': recursos locales fallidos '+localFailures.join(' | '));
     results.push({module:file,viewport:vp,httpStatus:status,...metrics,pageErrors,consoleErrors,consoleErrorDetails,localFailures});
    } catch(e){failures.push(file+'/'+vp.name+': '+e.message);results.push({module:file,viewport:vp,error:e.message,pageErrors,consoleErrors,consoleErrorDetails,localFailures});}
    finally{await page.close();}
   }
  }
  for(const width of PRODUCTION_WIDTHS){
   const page=await browser.newPage({viewport:{width,height:900},deviceScaleFactor:1});
   const errors=[],consoleErrors=[],consoleErrorDetails=[];page.on('pageerror',e=>errors.push(e.message));page.on('console',m=>{if(m.type()==='error'){const location=m.location();consoleErrors.push(m.text());consoleErrorDetails.push({type:m.type(),text:m.text(),url:location.url||null,lineNumber:location.lineNumber??null,columnNumber:location.columnNumber??null});}});
   let status=null;
   try{
    const response=await page.goto('http://127.0.0.1:4173/modulos/modulo5.html',{waitUntil:'networkidle',timeout:60000});
    status=response?.status()??null;
    await page.locator('.accordion').first().click();
    await page.waitForFunction(()=>{const img=document.querySelector('img[src="../assets/images/m5_multimetro_digital.svg"]');return !!img?.closest('.img-container')?.dataset.imageLayoutProcessed;},null,{timeout:15000});
    const metrics=await page.evaluate(()=>{const img=document.querySelector('img[src="../assets/images/m5_multimetro_digital.svg"]');const figure=img?.closest('.img-container');const caption=figure?.nextElementSibling;const a=figure?.getBoundingClientRect();const b=caption?.getBoundingClientRect();const doc=document.documentElement;return {figureClass:figure?.className||'',captionAdjacent:caption?.tagName==='P'&&!!caption.querySelector('em'),captionBelow:!!a&&!!b&&b.top>=a.bottom-1,floatStyle:figure?getComputedStyle(figure).float:'',imageLoaded:!!img&&img.complete&&img.naturalWidth>0,horizontalOverflow:doc.scrollWidth>innerWidth+1,documentWidth:doc.scrollWidth,viewportWidth:innerWidth};});
    if(status!==200)failures.push('modulo5.html/'+width+': HTTP '+status);
    if(!metrics.figureClass.split(/\s+/).some(name=>['figure-block-context','figure-block-horizontal'].includes(name)))failures.push('modulo5.html/'+width+': figura no quedó en formato de bloque ('+metrics.figureClass+')');
    if(!metrics.captionAdjacent||!metrics.captionBelow)failures.push('modulo5.html/'+width+': leyenda no permanece debajo y adyacente a la figura');
    if(metrics.floatStyle!=='none')failures.push('modulo5.html/'+width+': figura recibe float inesperado '+metrics.floatStyle);
    if(!metrics.imageLoaded)failures.push('modulo5.html/'+width+': SVG de multímetro no cargó');
    if(metrics.horizontalOverflow)failures.push('modulo5.html/'+width+': overflow '+metrics.documentWidth+'>'+metrics.viewportWidth);
    if(errors.length)failures.push('modulo5.html/'+width+': errores JS '+errors.join(' | '));
    results.push({module:'modulos/modulo5.html (producción)',viewport:{width,height:900},httpStatus:status,...metrics,pageErrors:errors,consoleErrors,consoleErrorDetails});
    await page.screenshot({path:path.join(OUTPUT,'production-m5-'+width+'.png'),fullPage:true,animations:'disabled'});
   }catch(e){failures.push('modulo5.html/'+width+': '+e.message);results.push({module:'modulos/modulo5.html (producción)',viewport:{width,height:900},error:e.message,pageErrors:errors,consoleErrors,consoleErrorDetails});}
   finally{await page.close();}
  }
  for(let number=1;number<=12;number++){
   for(const width of PRODUCTION_WIDTHS){
    const page=await browser.newPage({viewport:{width,height:900},deviceScaleFactor:1});
    const pageErrors=[],localFailures=[],consoleErrors=[],consoleErrorDetails=[];
    page.on('pageerror',e=>pageErrors.push(e.message));
    page.on('console',m=>{if(m.type()==='error'){const location=m.location();consoleErrors.push(m.text());consoleErrorDetails.push({type:m.type(),text:m.text(),url:location.url||null,lineNumber:location.lineNumber??null,columnNumber:location.columnNumber??null});}});
    page.on('requestfailed',r=>{const url=r.url(),error=r.failure()?.errorText||'failed';let decodedUrl=url;try{decodedUrl=decodeURIComponent(url)}catch{}const expectedPdfAbort=/\.pdf(?:$|[?#])/i.test(decodedUrl)&&/ERR_ABORTED/i.test(error);if(url.startsWith('http://127.0.0.1:4173/')&&!expectedPdfAbort)localFailures.push(url+': '+error);});
    let status=null;
    try{
     const response=await page.goto('http://127.0.0.1:4173/modulos/modulo'+number+'.html',{waitUntil:'networkidle',timeout:60000});
     status=response?.status()??null;
     const buttons=page.locator('.accordion');
     const count=await buttons.count();
     for(let i=0;i<count;i++){const button=buttons.nth(i);if(await button.getAttribute('aria-expanded')!=='true')await button.click();}
     await page.evaluate(async()=>{const imgs=Array.from(document.images);imgs.forEach(img=>img.loading='eager');await Promise.all(imgs.map(img=>img.decode().catch(()=>null)));});
     await page.waitForTimeout(200);
     const metrics=await page.evaluate(()=>{const d=document.documentElement,b=document.body;const imgs=Array.from(document.images).map(i=>({src:i.getAttribute('src')||'',loaded:i.complete&&i.naturalWidth>0,alt:i.getAttribute('alt')}));const tables=Array.from(document.querySelectorAll('table')).map(table=>{const wrapper=table.closest('.table-scroll'),style=wrapper?getComputedStyle(wrapper):null;return {className:table.className,rowCount:table.querySelectorAll('tbody tr').length,columnCount:table.querySelectorAll('thead th').length,tableWidth:Math.round(table.getBoundingClientRect().width),tableScrollWidth:table.scrollWidth,wrapperWidth:Math.round(wrapper?.getBoundingClientRect().width||0),wrapperScrollWidth:wrapper?.scrollWidth||0,wrapperClientWidth:wrapper?.clientWidth||0,scrollable:!!wrapper&&wrapper.scrollWidth>wrapper.clientWidth+1,overflowX:style?.overflowX||'',role:wrapper?.getAttribute('role')||'',ariaLabel:wrapper?.getAttribute('aria-label')||'',tabIndex:wrapper?.tabIndex??null};});const imageLayout=Array.from(document.querySelectorAll('.img-container img')).map(img=>{const r=img.getBoundingClientRect();const figure=img.closest('.img-container');const cls=figure?.className||'';return {className:cls,height:Math.round(r.height),width:Math.round(r.width),objectFit:getComputedStyle(img).objectFit,exception:/img-formulario-orden|img-formato-orden-trabajo|img-area-aseguramiento|img-procedimiento-recepcion|img-protocolo-inspeccion-visual|img-identificacion-vehiculo|img-paso-inspeccion|img-testigo-epc|img-testigos-compactos/.test(cls)||img.classList.contains('remote-control-icon')||img.classList.contains('warning-icon')||location.pathname.endsWith('/modulo7.html')};});const imageContext=Array.from(document.images).map(img=>{const box=img.closest('.img-container')||img.parentElement;const step=img.closest('li');const contextBlock=box?.closest('.text-block')||box?.parentElement;const siblings=Array.from(contextBlock?.children||[]);const anchor=step||box;const index=siblings.indexOf(anchor);const prev=index>=0?siblings.slice(0,index).reverse().find(el=>!el.querySelector('img')&&(el.innerText||'').trim()):null;const next=index>=0?siblings.slice(index+1).find(el=>!el.querySelector('img')&&(el.innerText||'').trim()):null;const heading=index>=0?siblings.slice(0,index).reverse().find(el=>/^H[1-4]$/.test(el.tagName)):null;const r=box?.getBoundingClientRect(),pr=prev?.getBoundingClientRect(),nr=next?.getBoundingClientRect();return {src:img.getAttribute('src')||'',alt:img.getAttribute('alt')||'',containerClass:box?.className||'',naturalWidth:img.naturalWidth,naturalHeight:img.naturalHeight,renderWidth:Math.round(r?.width||0),renderHeight:Math.round(r?.height||0),heading:(heading?.innerText||'').trim().slice(0,120),stepText:(step?.querySelector('.procedure-step__text')?.innerText||'').trim().slice(0,180),previousText:(prev?.innerText||'').trim().slice(0,180),nextText:(next?.innerText||'').trim().slice(0,180),gapBefore:pr&&r?Math.round(r.top-pr.bottom):null,gapAfter:nr&&r?Math.round(nr.top-r.bottom):null};});const warningIcons=Array.from(document.querySelectorAll('img.warning-icon')).map(img=>{const r=img.getBoundingClientRect();return {width:Math.round(r.width),height:Math.round(r.height),naturalWidth:img.naturalWidth,naturalHeight:img.naturalHeight,m2Responsive:img.classList.contains('warning-icon--m2')};});const remoteIcons=Array.from(document.querySelectorAll('img.remote-control-icon')).map(img=>{const r=img.getBoundingClientRect(),s=getComputedStyle(img);return {width:Math.round(r.width),height:Math.round(r.height),background:s.backgroundColor,padding:s.padding,borderRadius:s.borderRadius};});const defaultHeightMismatch=imageLayout.filter(i=>!i.exception&&Math.abs(i.height-260)>1);const expectedM2WarningWidth=Math.min(80,Math.max(34,innerWidth*.08));const warningIconMismatch=warningIcons.filter(i=>{const expectedWidth=i.m2Responsive?expectedM2WarningWidth:34;const expectedHeight=i.naturalWidth&&i.naturalHeight?expectedWidth*i.naturalHeight/i.naturalWidth:expectedWidth;return Math.abs(i.width-expectedWidth)>2||Math.abs(i.height-expectedHeight)>2;});const remoteIconMismatch=remoteIcons.filter(i=>i.height!==24||i.width>24||i.background!=='rgba(0, 0, 0, 0)'||i.padding!=='0px'||i.borderRadius!=='0px');const procedureSteps=Array.from(document.querySelectorAll('.procedure-steps>li')).map(li=>({text:li.querySelector('.procedure-step__text')?.textContent.trim()||'',images:Array.from(li.querySelectorAll('.procedure-step__media img')).map(img=>({src:img.getAttribute('src'),loaded:img.complete&&img.naturalWidth>0,width:Math.round(img.getBoundingClientRect().width),height:Math.round(img.getBoundingClientRect().height)}))}));const epc=document.querySelector('.img-testigo-epc img');const epcRect=epc?.getBoundingClientRect();const reception=document.querySelector('.img-procedimiento-recepcion img');const orderForm=document.querySelector('.img-formulario-orden img[src$="m3_formato_orden_trabajo_recepcion.webp"]')||document.querySelector('.img-formato-orden-trabajo img');const pair=document.querySelector('.inspection-image-pair');const pairHint=document.getElementById('inspection-image-pair-hint');const inspectionPair=pair?{role:pair.getAttribute('role'),ariaLabel:pair.getAttribute('aria-label'),ariaDescribedBy:pair.getAttribute('aria-describedby'),tabIndex:pair.tabIndex,overflowX:getComputedStyle(pair).overflowX,clientWidth:pair.clientWidth,scrollWidth:pair.scrollWidth,hintText:(pairHint?.textContent||'').trim(),hintDisplay:pairHint?getComputedStyle(pairHint).display:'missing',images:Array.from(pair.querySelectorAll('img')).map(img=>({src:img.getAttribute('src')||'',loaded:img.complete&&img.naturalWidth>0,width:Math.round(img.getBoundingClientRect().width),height:Math.round(img.getBoundingClientRect().height),top:Math.round(img.getBoundingClientRect().top)}))}:null;const redundantLockCopyCount=Array.from(document.querySelectorAll('.img-container p em')).filter(el=>el.textContent.includes('Referencia del control remoto:')).length;const formContainers=Array.from(document.querySelectorAll('.img-formulario-orden img[src$="m3_formato_orden_trabajo_recepcion.webp"],.img-formato-orden-trabajo img')).map(img=>{const box=img.closest('.img-container');return {className:box?.className||'',src:img.getAttribute('src')||'',loaded:img.complete&&img.naturalWidth>0,zoomHref:box?.querySelector('.image-zoom-link')?.getAttribute('href')||null,zoomText:(box?.querySelector('.image-zoom-link')?.textContent||'').trim(),target:box?.querySelector('.image-zoom-link')?.getAttribute('target')||null,rel:box?.querySelector('.image-zoom-link')?.getAttribute('rel')||null};});const editorialInfographics=Array.from(document.querySelectorAll('.img-area-aseguramiento img,.img-procedimiento-recepcion img,.img-protocolo-inspeccion-visual img,.img-identificacion-vehiculo img')).map(img=>({className:img.closest('.img-container')?.className||'',loaded:img.complete&&img.naturalWidth>0,maxWidth:getComputedStyle(img).maxWidth,maxHeight:getComputedStyle(img).maxHeight,objectFit:getComputedStyle(img).objectFit}));const tableScrollHints=Array.from(document.querySelectorAll('.table-scroll-hint')).map(el=>({text:(el.innerText||'').trim(),display:getComputedStyle(el).display,visible:el.getBoundingClientRect().height>0}));const imageSequences=Array.from(document.querySelectorAll('.image-sequence')).map(group=>{const r=group.getBoundingClientRect();const images=Array.from(group.querySelectorAll(':scope > .img-container img')).map(img=>{const ir=img.getBoundingClientRect();return {src:(img.getAttribute('src')||'').split('/').pop(),loaded:img.complete&&img.naturalWidth>0,top:Math.round(ir.top),width:Math.round(ir.width),height:Math.round(ir.height)};});const hint=group.nextElementSibling;return {className:group.className,role:group.getAttribute('role'),ariaLabel:group.getAttribute('aria-label'),tabIndex:group.tabIndex,overflowX:getComputedStyle(group).overflowX,clientWidth:group.clientWidth,scrollWidth:group.scrollWidth,top:Math.round(r.top),hintText:(hint?.textContent||'').trim(),hintDisplay:hint?getComputedStyle(hint).display:'missing',images};});const m7FordPhysicalPhotoCount=Array.from(document.images).filter(img=>(img.getAttribute('src')||'').endsWith('ford-territory-2025-fusilera-fisica.webp')).length;const m7FordCompositionCount=Array.from(document.images).filter(img=>(img.getAttribute('src')||'').endsWith('ford-territory-2025-rele-encendido-ry02.png')).length;const m7FordLegacyCount=Array.from(document.images).filter(img=>/ford-territory-2025-(rele-encendido-ry02|fusible-encendido-f29)\.webp$/.test(img.getAttribute('src')||'')).length;const m7ElectricalWarningSrc=Array.from(document.querySelectorAll('figure')).find(f=>(f.querySelector('figcaption')?.textContent||'').includes('precaución de intervención'))?.querySelector('img')?.getAttribute('src')||'';const m7MotorcycleWarningSrc=Array.from(document.querySelectorAll('figure')).find(f=>(f.querySelector('figcaption')?.textContent||'').includes('configuración eléctrica de las motocicletas'))?.querySelector('img')?.getAttribute('src')||''; // `imageSequences` debe exponerse en las métricas productivas: las aserciones responsive M1–M10 consumen este inventario.
// El QA verifica que cada región tenga un nombre accesible contextual y único.
      return {imageSequences,m7FordPhysicalPhotoCount,m7FordCompositionCount,m7FordLegacyCount,m7ElectricalWarningSrc,m7MotorcycleWarningSrc,title:document.title,viewportWidth:innerWidth,documentWidth:Math.max(d.scrollWidth,b?.scrollWidth||0),horizontalOverflow:Math.max(d.scrollWidth,b?.scrollWidth||0)>innerWidth+1,tables,tableScrollHints,imageCount:imgs.length,brokenImages:imgs.filter(i=>!i.loaded),missingAlt:imgs.filter(i=>i.alt===null),emptyAlt:imgs.filter(i=>i.alt==='').length,accordionCount:document.querySelectorAll('.accordion').length,expandedAccordionCount:document.querySelectorAll('.accordion[aria-expanded="true"]').length,bodyHeight:b?.scrollHeight||0,imageLayoutCount:imageLayout.length,imageLayout,defaultHeightMismatch,warningIcons,warningIconMismatch,remoteIcons,remoteIconMismatch,procedureSteps,epc:epcRect?{width:Math.round(epcRect.width),height:Math.round(epcRect.height)}:null,procedureMaxWidth:reception?getComputedStyle(reception).maxWidth:null,orderFormMaxWidth:orderForm?getComputedStyle(orderForm).maxWidth:null,procedureMaxHeight:reception?getComputedStyle(reception).maxHeight:null,orderFormMaxHeight:orderForm?getComputedStyle(orderForm).maxHeight:null,editorialInfographics,formContainers,inspectionPair,redundantLockCopyCount,orderImages:Array.from(document.querySelectorAll('.img-formulario-orden img[src$="m3_formato_orden_trabajo_recepcion.webp"],.img-formato-orden-trabajo img')).map(img=>({maxWidth:getComputedStyle(img).maxWidth,maxHeight:getComputedStyle(img).maxHeight})),imageContext,headingAlignments:Array.from(document.querySelectorAll('.manual-layout>.container main h1,.manual-layout>.container main h2,.manual-layout>.container main h3,.manual-layout>.container main h4')).map(h=>getComputedStyle(h).textAlign),paragraphAlignments:Array.from(document.querySelectorAll('.manual-layout>.container .text-block p')).map(p=>({align:getComputedStyle(p).textAlign,hyphens:getComputedStyle(p).hyphens})),compactStepAlignments:Array.from(document.querySelectorAll('.procedure-step__text,.feasibility-flow li,.diagnostic-flow li')).map(el=>getComputedStyle(el).textAlign)};});
     const tableRegionFocused=await page.evaluate(()=>{const region=document.querySelector('.table-scroll');if(!region)return true;region.focus();return document.activeElement===region;});
     if(metrics.tables.some(t=>t.scrollable)&&!tableRegionFocused)failures.push('production M'+number+'/'+width+': región de tabla no recibe foco de teclado');
     if(number===8&&metrics.tables.length&& (metrics.tables[0].rowCount!==8||metrics.tables[0].columnCount!==2))failures.push('production M8/'+width+': la tabla de fallas debe conservar 8 filas y 2 columnas');
     if(number===10&&metrics.tables.length&& (metrics.tables[0].rowCount!==4||metrics.tables[0].columnCount!==2))failures.push('production M10/'+width+': la tabla de versiones debe conservar 4 filas y 2 columnas');
     if(number===11){const pinRows=await page.locator('#st907-pinout tbody tr').count();const images=await page.locator('figure.source-image-figure img').evaluateAll(items=>items.map(img=>({src:img.getAttribute('src')||'',alt:img.getAttribute('alt')||'',loaded:img.complete&&img.naturalWidth>0})));const pdfRefs=await page.locator('iframe[src*=".pdf"],embed[src*=".pdf"],object[data*=".pdf"],a[href*=".pdf"]').count();const copy=(await page.locator('body').innerText()).toLowerCase();if(pinRows!==4)failures.push('production M11/'+width+': la tabla de pines debe conservar cuatro conexiones');if(images.length!==2||images.some(img=>!img.loaded||!img.alt.trim()||!img.src.includes('st907_')))failures.push('production M11/'+width+': faltan las dos imágenes estáticas accesibles del ST-907');if(pdfRefs!==0)failures.push('production M11/'+width+': no debe haber visores ni enlaces PDF');if(!copy.includes('r2')||!copy.includes('solo la ubicación'))failures.push('production M11/'+width+': faltan las instrucciones de registro R2 o el alcance de prueba de ubicación');}
     if(number===12){const imgs=await page.locator('figure img').evaluateAll(xs=>xs.map(x=>({src:x.getAttribute('src')||'',alt:x.getAttribute('alt')||'',loaded:x.complete&&x.naturalWidth>0})));const pdf=await page.locator('iframe[src*=".pdf"],embed[src*=".pdf"],object[data*=".pdf"],a[href*=".pdf"]').count();const text=(await page.locator('main').innerText()).trim();if(imgs.length===0||imgs.some(x=>!x.loaded||!x.alt.trim()))failures.push('production M12/'+width+': imágenes ausentes, rotas o sin alt');if(pdf!==0)failures.push('production M12/'+width+': no debe haber visor/enlace PDF');if(text.length<500)failures.push('production M12/'+width+': contenido extraído insuficiente');}
     if(number===8||number===10){
      const visibleHints=metrics.tableScrollHints.filter(h=>h.visible&&h.display!=='none'&&h.text.includes('Desliza'));
      if(width===390&&visibleHints.length!==1)failures.push('production M'+number+'/'+width+': falta la indicación visible de desplazamiento horizontal');
      if(width===1440&&metrics.tableScrollHints.some(h=>h.visible&&h.display!=='none'))failures.push('production M'+number+'/'+width+': la indicación móvil no debe mostrarse en escritorio');
     }
     if(number===5){
      const diagram=page.locator('img[src*="m5_cable_coaxial_fibra_optica.webp"]');
      if(await diagram.count()!==1)failures.push('production M5/'+width+': falta el diagrama coaxial/fibra');
      else if(!await diagram.evaluate(img=>img.complete&&img.naturalWidth>0&&!!img.alt.trim()&&!!img.closest('figure')?.querySelector('figcaption')))failures.push('production M5/'+width+': diagrama coaxial/fibra no carga o carece de alt/pie');
     }
     if(status!==200)failures.push('production M'+number+'/'+width+': HTTP '+status);
     if(metrics.horizontalOverflow)failures.push('production M'+number+'/'+width+': overflow '+metrics.documentWidth+'>'+metrics.viewportWidth);
     const sequenceLabels=metrics.imageSequences.map(g=>g.ariaLabel);if(new Set(sequenceLabels).size!==sequenceLabels.length)failures.push('production M'+number+'/'+width+': las regiones de grupos de imágenes deben tener nombres accesibles únicos');
      const invalidImageSequences=metrics.imageSequences.filter(g=>{const mobileM7=number===7&&width<=850&&g.className.split(/\s+/).includes('image-sequence--m7');const layoutOk=mobileM7?g.images.every((i,index)=>index===0||i.top>g.images[index-1].top):g.images.every(i=>Math.abs(i.top-g.images[0].top)<=1);const overflowOk=mobileM7?g.overflowX==='visible':['auto','scroll'].includes(g.overflowX);return g.images.length<2||g.images.some(i=>!i.loaded)||!layoutOk||g.role!=='region'||!g.ariaLabel?.startsWith('Imágenes relacionadas: ')||g.tabIndex!==0||!overflowOk;});if(invalidImageSequences.length)failures.push('production M'+number+'/'+width+': grupo de imágenes incompleto, desalineado o sin accesibilidad '+JSON.stringify(invalidImageSequences));
     if(width===390&&metrics.imageSequences.some(g=>{const mobileM7=number===7&&g.className.split(/\s+/).includes('image-sequence--m7');return g.hintText!=='Desliza horizontalmente para ver las demás imágenes.'||(mobileM7?g.hintDisplay!=='none':g.hintDisplay==='none');}))failures.push('production M'+number+'/'+width+': aviso móvil de grupos de imágenes incorrecto');
     if(width===1440&&metrics.imageSequences.some(g=>g.hintDisplay!=='none'))failures.push('production M'+number+'/'+width+': aviso de desplazamiento visible en escritorio');
     if(number===7){const requiredPairs=[['m2_configuracion_del_relee_1.png','m2_configuracion_del_relee_2.png'],['m2_configuracion_del_relee_4.png','m2_configuracion_del_relee_5.png'],['m2_empalmes_1.png','m2_empalmes_2.png']];const m7Groups=metrics.imageSequences.filter(g=>g.className.split(/\\s+/).includes('image-sequence--m7'));const grouped=m7Groups.map(g=>g.images.map(i=>i.src));if(m7Groups.length!==3||requiredPairs.some(pair=>!grouped.some(group=>pair.every(src=>group.includes(src)))))failures.push('production M7/'+width+': se esperan tres secuencias M7 accesibles con las parejas de relés y motocicleta '+JSON.stringify(grouped));if(metrics.m7FordCompositionCount!==1||metrics.m7FordLegacyCount!==0||metrics.m7FordPhysicalPhotoCount!==1)failures.push('production M7/'+width+': composición Ford o inventario físico/legacy incorrecto '+JSON.stringify({composition:metrics.m7FordCompositionCount,physical:metrics.m7FordPhysicalPhotoCount,legacy:metrics.m7FordLegacyCount}));if(!metrics.m7ElectricalWarningSrc.endsWith('warning_icon1.png')||!metrics.m7MotorcycleWarningSrc.endsWith('m7_advertencia_circuito.png'))failures.push('production M7/'+width+': color de triángulo no corresponde al nivel de riesgo '+JSON.stringify({electrical:metrics.m7ElectricalWarningSrc,motorcycle:metrics.m7MotorcycleWarningSrc}));}

     if(metrics.brokenImages.length)failures.push('production M'+number+'/'+width+': '+metrics.brokenImages.length+' imágenes rotas');
     for(const table of metrics.tables){if(table.scrollable&&(!table.overflowX.match(/auto|scroll/)||table.role!=='region'||!table.ariaLabel||table.tabIndex!==0))failures.push('production M'+number+'/'+width+': tabla desplazable sin wrapper accesible '+JSON.stringify(table));}
     if(width===390&&(number===8||number===10)&&metrics.tables.some(t=>t.tableScrollWidth>t.wrapperClientWidth+1)&&!metrics.tables.some(t=>t.scrollable&&t.role==='region'&&t.ariaLabel&&t.tabIndex===0))failures.push('production M'+number+'/'+width+': falta región de tabla desplazable accesible');
     if(metrics.tables.length&&metrics.tables.some(t=>t.tableWidth>t.wrapperWidth+1)&&!metrics.tables.some(t=>t.scrollable))failures.push('production M'+number+'/'+width+': tabla excede su contenedor sin scroll interno');
     if(metrics.missingAlt.length)failures.push('production M'+number+'/'+width+': '+metrics.missingAlt.length+' imágenes sin atributo alt');
     if(metrics.expandedAccordionCount!==metrics.accordionCount)failures.push('production M'+number+'/'+width+': acordeones no expandidos');
     if(metrics.defaultHeightMismatch.length)failures.push('production M'+number+'/'+width+': '+metrics.defaultHeightMismatch.length+' imágenes editoriales no miden 260px');
     if(metrics.warningIconMismatch.length)failures.push('production M'+number+'/'+width+': '+metrics.warningIconMismatch.length+' iconos de advertencia no conservan su tamaño y proporción natural');
     if(metrics.remoteIconMismatch.length)failures.push('production M'+number+'/'+width+': '+metrics.remoteIconMismatch.length+' iconos remotos no cumplen 24px');
     if(number===3){
      const expected=['m3_freno_estacionamiento.webp','m3_selector_cambios.webp','m3_cambio_manual_velocidades.webp','m3_giro_llave_y_testigos.webp','m1_inspeccion_de_vehiculo_7.png','m3_pedal_freno_arranque.webp','m3_boton_start_stop.webp'];
      const actual=metrics.procedureSteps.flatMap(step=>step.images.map(img=>(img.src||'').split('/').pop()));
      if(metrics.procedureSteps.length!==6)failures.push('production M3/'+width+': se esperaban 6 pasos de procedimiento, hay '+metrics.procedureSteps.length);
      if(JSON.stringify(actual)!==JSON.stringify(expected))failures.push('production M3/'+width+': orden de imágenes de pasos incorrecto ('+actual.join(', ')+')');
      if(metrics.procedureSteps.some(step=>step.images.some(img=>!img.loaded||img.height>(width<=700?100:120))))failures.push('production M3/'+width+': imagen de paso ausente o fuera de escala');
      if(!metrics.epc||metrics.epc.width>72||metrics.epc.height>30)failures.push('production M3/'+width+': testigo EPC fuera de escala '+JSON.stringify(metrics.epc));
     if(metrics.orderImages.some(i=>i.maxWidth!==metrics.procedureMaxWidth||i.maxHeight!==metrics.procedureMaxHeight))failures.push('production M3/'+width+': orden/formulario no comparten límites con procedimiento de recepción '+JSON.stringify(metrics.orderImages));
      if(metrics.formContainers.length!==1||metrics.formContainers[0].src!=='../assets/images/m3_formato_orden_trabajo_recepcion.webp'||!metrics.formContainers[0].loaded||metrics.formContainers[0].zoomHref!==metrics.formContainers[0].src||metrics.formContainers[0].zoomText!=='Ver formulario ampliado'||metrics.formContainers[0].target!=='_blank'||metrics.formContainers[0].rel!=='noopener noreferrer')failures.push('production M3/'+width+': debe existir una única imagen WebP canónica con enlace ampliado accesible y seguro '+JSON.stringify(metrics.formContainers));
      if(!metrics.inspectionPair||metrics.inspectionPair.role!=='region'||metrics.inspectionPair.ariaLabel!=='Imágenes de inspección exterior'||metrics.inspectionPair.ariaDescribedBy!=='inspection-image-pair-hint'||metrics.inspectionPair.tabIndex!==0||!['auto','scroll'].includes(metrics.inspectionPair.overflowX)||metrics.inspectionPair.images.length!==2||metrics.inspectionPair.images.some(i=>!i.loaded||i.height!==260)||Math.abs(metrics.inspectionPair.images[0].top-metrics.inspectionPair.images[1].top)>1||metrics.inspectionPair.hintText!=='Desliza horizontalmente para ver la segunda imagen.'||(width<=700&&metrics.inspectionPair.hintDisplay==='none')||(width>700&&metrics.inspectionPair.hintDisplay!=='none'))failures.push('production M3/'+width+': pareja 21/22 sin fila horizontal, scroll, indicación móvil o accesibilidad '+JSON.stringify(metrics.inspectionPair));
      if(metrics.redundantLockCopyCount!==0)failures.push('production M3/'+width+': permanece la frase redundante de referencia del control remoto');
      if(width<=700&&metrics.inspectionPair&&metrics.inspectionPair.scrollWidth<=metrics.inspectionPair.clientWidth+1)failures.push('production M3/'+width+': el scroll horizontal interno de las imágenes 21/22 no está disponible');
      if(metrics.procedureMaxWidth!==metrics.orderFormMaxWidth||metrics.procedureMaxHeight!==metrics.orderFormMaxHeight)failures.push('production M3/'+width+': procedimiento y formulario no comparten límites ('+metrics.procedureMaxWidth+'×'+metrics.procedureMaxHeight+' / '+metrics.orderFormMaxWidth+'×'+metrics.orderFormMaxHeight+')');
      if(metrics.editorialInfographics.length!==4||metrics.editorialInfographics.some(i=>!i.loaded||i.maxWidth!==metrics.orderFormMaxWidth||i.maxHeight!==metrics.orderFormMaxHeight||i.objectFit!=='contain'))failures.push('production M3/'+width+': las cuatro infografías no comparten límites con el formulario de referencia '+JSON.stringify(metrics.editorialInfographics));
      const heightTargets=metrics.procedureSteps.flatMap(step=>step.images).filter(i=>['m3_giro_llave_y_testigos.webp','m1_inspeccion_de_vehiculo_7.png','m3_pedal_freno_arranque.webp'].includes((i.src||'').split('/').pop()));
      const expectedStepHeight=width<=700?100:120;
      if(heightTargets.length!==3||heightTargets.some(i=>i.height!==expectedStepHeight))failures.push('production M3/'+width+': las tres imágenes de encendido deben medir '+expectedStepHeight+'px '+JSON.stringify(heightTargets));
     if(metrics.headingAlignments.some(value=>value!=='left'))failures.push('production M'+number+'/'+width+': hay títulos que no están alineados a la izquierda');
     if(metrics.paragraphAlignments.some(p=>p.align!=='justify'||p.hyphens!=='auto'))failures.push('production M'+number+'/'+width+': párrafos sin justificación o guionado automático');
     if(metrics.compactStepAlignments.some(value=>value!=='left'))failures.push('production M'+number+'/'+width+': tarjetas de pasos con texto excesivamente justificado');
     }
     if(pageErrors.length)failures.push('production M'+number+'/'+width+': errores JS '+pageErrors.join(' | '));
     if(localFailures.length)failures.push('production M'+number+'/'+width+': recursos locales fallidos '+localFailures.join(' | '));
     results.push({module:'producción M'+number,viewport:{width,height:900},httpStatus:status,...metrics,pageErrors,consoleErrors,consoleErrorDetails,localFailures});
     await page.evaluate(()=>window.scrollTo(0,0));
     await page.screenshot({path:path.join(OUTPUT,'production-module-m'+number+'-'+width+'.png'),fullPage:true,animations:'disabled'});
    }catch(e){failures.push('production M'+number+'/'+width+': '+e.message);results.push({module:'producción M'+number,viewport:{width,height:900},error:e.message,pageErrors,consoleErrors,consoleErrorDetails,localFailures});}
    finally{await page.close();}
   }
  }

  const presentationPages=[
   {file:'presentaciones/Capacitacion_Tecnica_GPS.html',expectedImages:11},
   {file:'presentaciones/Plantilla.html',expectedImages:2}
  ];
  for(const item of presentationPages){
   if(!fs.existsSync(path.join(ROOT,item.file))){failures.push(item.file+': archivo inexistente');continue;}
   for(const vp of [{name:'mobile-390',width:390,height:844},{name:'desktop-1366',width:1366,height:900}]){
    const page=await browser.newPage({viewport:{width:vp.width,height:vp.height},deviceScaleFactor:1});
    const pageErrors=[],localFailures=[],consoleErrors=[],consoleErrorDetails=[];
    page.on('pageerror',e=>pageErrors.push(e.message));
    page.on('console',m=>{if(m.type()==='error'){const location=m.location();consoleErrors.push(m.text());consoleErrorDetails.push({type:m.type(),text:m.text(),url:location.url||null,lineNumber:location.lineNumber??null,columnNumber:location.columnNumber??null});}});
    page.on('requestfailed',r=>{const url=r.url(),error=r.failure()?.errorText||'failed';let decodedUrl=url;try{decodedUrl=decodeURIComponent(url)}catch{}const expectedPdfAbort=/\.pdf(?:$|[?#])/i.test(decodedUrl)&&/ERR_ABORTED/i.test(error);if(url.startsWith('http://127.0.0.1:4173/')&&!expectedPdfAbort)localFailures.push(url+': '+error);});
    let status=null;
    try{
     const response=await page.goto('http://127.0.0.1:4173/'+item.file,{waitUntil:'load',timeout:45000});
     status=response?.status()??null;
     await page.evaluate(async()=>{const imgs=Array.from(document.images);imgs.forEach(img=>img.loading='eager');await Promise.all(imgs.map(img=>img.decode().catch(()=>null)));});
     const metrics=await page.evaluate(()=>{const d=document.documentElement,b=document.body;const imgs=Array.from(document.images).map(img=>({src:img.getAttribute('src')||'',loaded:img.complete&&img.naturalWidth>0,alt:img.getAttribute('alt')}));return {title:document.title,viewportWidth:innerWidth,documentWidth:Math.max(d.scrollWidth,b?.scrollWidth||0),horizontalOverflow:Math.max(d.scrollWidth,b?.scrollWidth||0)>innerWidth+1,imageCount:imgs.length,brokenImages:imgs.filter(img=>!img.loaded),missingAlt:imgs.filter(img=>img.alt===null||!img.alt.trim()),images:imgs};});
     if(status!==200)failures.push(item.file+'/'+vp.name+': HTTP '+status);
     if(metrics.imageCount!==item.expectedImages)failures.push(item.file+'/'+vp.name+': se esperaban '+item.expectedImages+' imágenes, hay '+metrics.imageCount);
     if(metrics.brokenImages.length)failures.push(item.file+'/'+vp.name+': '+metrics.brokenImages.length+' imágenes locales rotas '+JSON.stringify(metrics.brokenImages));
     if(metrics.missingAlt.length)failures.push(item.file+'/'+vp.name+': '+metrics.missingAlt.length+' imágenes sin alt');
     if(metrics.horizontalOverflow)failures.push(item.file+'/'+vp.name+': overflow horizontal '+metrics.documentWidth+'>'+metrics.viewportWidth);
     if(pageErrors.length)failures.push(item.file+'/'+vp.name+': errores JS '+pageErrors.join(' | '));
     if(localFailures.length)failures.push(item.file+'/'+vp.name+': recursos locales fallidos '+localFailures.join(' | '));
     results.push({module:item.file,viewport:vp,httpStatus:status,...metrics,pageErrors,localFailures,consoleErrors,consoleErrorDetails});
     await page.screenshot({path:path.join(OUTPUT,path.basename(item.file,'.html')+'-'+vp.name+'.png'),fullPage:true,animations:'disabled'});
    }catch(e){failures.push(item.file+'/'+vp.name+': '+e.message);results.push({module:item.file,viewport:vp,error:e.message,pageErrors,consoleErrors,consoleErrorDetails,localFailures});}
    finally{await page.close();}
   }
  }
 {
  const expectedEmbeds=[
   {id:'qtF-RcteLsk',title:'Video: identificación de líneas y Sleep Mode'},
   {id:'gukqmK_ywoU',title:'Video: bomba de combustible — método tradicional'},
   {id:'Cn7qpCiL9WU',title:'Video: bomba de combustible — método tipo ignición'},
   {id:'qtF-RcteLsk',title:'Video: alimentación temporizada de la bomba'},
   {id:'IfSSr1jprfs',title:'Video: ejemplo Yamaha WR155 — método de apagado'},
   {id:'IfSSr1jprfs',title:'Video: métodos de apagado en motocicletas'}
  ];
  const expectedUniqueIds=[...new Set(expectedEmbeds.map(item=>item.id))];
  const page=await browser.newPage({viewport:{width:1366,height:900},deviceScaleFactor:1});
  const embedResponses=new Map(),consoleErrors=[],consoleErrorDetails=[];
   page.on('console',m=>{if(m.type()==='error'){const location=m.location();consoleErrors.push(m.text());consoleErrorDetails.push({type:m.type(),text:m.text(),url:location.url||null,lineNumber:location.lineNumber??null,columnNumber:location.columnNumber??null});}});
  page.on('response',response=>{const url=response.url();if(url.includes('youtube-nocookie.com/embed/')){const id=new URL(url).pathname.split('/').pop();embedResponses.set(id,response.status());}});
  try{
   const response=await page.goto('http://127.0.0.1:4173/modulos/modulo7.html',{waitUntil:'domcontentloaded',timeout:60000});
   const frameWaiters=expectedUniqueIds.map(id=>page.waitForEvent('framenavigated',{predicate:frame=>frame.url().startsWith('https://www.youtube-nocookie.com/embed/'+id),timeout:30000}).then(()=>true).catch(()=>false));
   const buttons=page.locator('.accordion');
   for(let i=0;i<await buttons.count();i++){const button=buttons.nth(i);if(await button.getAttribute('aria-expanded')!=='true')await button.click();}
   const iframeData=await page.locator('iframe[src*="youtube-nocookie.com/embed/"]').evaluateAll(frames=>frames.map(frame=>({src:frame.src,title:frame.title,loading:frame.loading})));
   const ids=iframeData.map(frame=>{try{return new URL(frame.src).pathname.split('/').pop()}catch{return ''}});
   const uniqueIds=new Set(ids);
   if(response?.status()!==200)failures.push('M7 embeds: página local HTTP '+(response?.status()??'sin respuesta'));
   if(iframeData.length!==expectedEmbeds.length)failures.push('M7 embeds: se esperaban 6 contextos iframe, hay '+iframeData.length);
   if(uniqueIds.size!==expectedUniqueIds.length||expectedUniqueIds.some(id=>!ids.includes(id)))failures.push('M7 embeds: IDs únicos faltantes o inesperados '+JSON.stringify(ids));
   if(iframeData.some((frame,index)=>frame.title!==expectedEmbeds[index]?.title||new URL(frame.src).hostname!=='www.youtube-nocookie.com'||new URL(frame.src).pathname.split('/').pop()!==expectedEmbeds[index]?.id))failures.push('M7 embeds: título, ID u host no coincide con el contexto esperado '+JSON.stringify(iframeData));
   await page.locator('iframe[src*="youtube-nocookie.com/embed/"]').evaluateAll(frames=>frames.forEach(frame=>frame.loading='eager'));
   const navigationResults=await Promise.all(frameWaiters);
   const frameResults=[];
   for(const id of expectedUniqueIds){
    const item=expectedEmbeds.find(candidate=>candidate.id===id);
    const frameUrl='https://www.youtube-nocookie.com/embed/'+id;
    let frameLoaded=false,frameError=null,videoElementCount=0,playerError='';
    try{
     const frame=page.frames().find(candidate=>candidate.url().startsWith(frameUrl));
     if(!frame||!navigationResults[expectedUniqueIds.indexOf(id)])throw new Error('frame no completó la navegación externa');
     await frame.waitForLoadState('domcontentloaded',{timeout:30000});
     frameLoaded=true;
     videoElementCount=await frame.locator('video').count().catch(()=>0);
     playerError=await frame.locator('.ytp-error').innerText({timeout:1500}).catch(()=> '');
    }catch(error){frameError=error.message;}
    const status=embedResponses.get(item.id)??null;
    if(status!==200)failures.push('M7 embed '+item.id+': HTTP externo '+(status??'sin respuesta'));
    if(!frameLoaded)failures.push('M7 embed '+item.id+': frame no cargó ('+frameError+')');
    if(playerError.trim())failures.push('M7 embed '+item.id+': reproductor informa error '+playerError.trim().slice(0,180));
    frameResults.push({id:item.id,title:item.title,httpStatus:status,frameLoaded,videoElementCount,playerReady:videoElementCount>0&&!playerError.trim(),playerError,frameError,playbackVerified:false});
   }
   results.push({module:'M7 embeds YouTube',viewport:{width:1366,height:900},httpStatus:response?.status()??null,iframeCount:iframeData.length,uniqueIds:uniqueIds.size,frameResults,playbackVerified:false,consoleErrors,consoleErrorDetails});
  }catch(error){failures.push('M7 embeds: '+error.message);results.push({module:'M7 embeds YouTube',viewport:{width:1366,height:900},error:error.message,playbackVerified:false,consoleErrors,consoleErrorDetails});}
  finally{await page.close();}
 }
 } finally {await browser.close();}
 for (const result of results) {
  const messages=result.consoleErrors||[],details=result.consoleErrorDetails||[];
  if(messages.length!==details.length)failures.push(result.module+': captura de consola incompleta ('+messages.length+'/'+details.length+')');
  for(let i=0;i<Math.min(messages.length,details.length);i++)if(messages[i]!==details[i].text)failures.push(result.module+': detalle de consola '+(i+1)+' no coincide con el mensaje');
 }
 const consoleDiagnostics=results.flatMap(result=>(result.consoleErrorDetails||[]).map(detail=>({module:result.module,viewport:result.viewport?.width??null,...detail,origin:!detail.url?'sin ubicación':detail.url.startsWith('http://127.0.0.1:4173/')?'local':'externo/otro'})));
 const report={generatedAt:new Date().toISOString(),browser:'Chromium (Playwright)',consoleErrorCount:consoleDiagnostics.length,consoleDiagnostics,testedModules:10,testedViewports:VIEWPORTS,productionViewports:PRODUCTION_WIDTHS,additionalProductionChecks:PRODUCTION_WIDTHS.length,additionalProductionModuleChecks:12*PRODUCTION_WIDTHS.length,additionalPresentationChecks:4,additionalVideoEmbedChecks:1,executions:results.length,failures:failures.length,status:failures.length?'FAIL':'PASS',failureDetails:failures,results};
 fs.writeFileSync(path.join(OUTPUT,'report.json'),JSON.stringify(report,null,2));
 const rows=results.map(r=>'| '+r.module+' | '+(r.viewport?.width||'-')+'×'+(r.viewport?.height||'-')+' | '+(r.httpStatus??'-')+' | '+(r.documentWidth??'-')+' | '+(r.horizontalOverflow?'Sí':'No')+' | '+(r.brokenImages?.length??'-')+' | '+(r.missingAlt?.length??'-')+' | '+(r.pageErrors?.length??'-')+' |');
 const md=['# QA visual responsive — manual','', '- Fecha UTC: '+report.generatedAt,'- Motor: '+report.browser,'- Cobertura: 40 mockups M1–M10 + '+PRODUCTION_WIDTHS.length+' pruebas de figura/leyenda M5 + '+(12*PRODUCTION_WIDTHS.length)+' páginas productivas M1–M12 ('+PRODUCTION_WIDTHS.join('/')+' px) + 4 presentaciones + 1 prueba de embeds M7 = '+results.length+' ejecuciones','- Resultado: **'+report.status+'**','- Incidencias: '+failures.length,'','| Mockup | Viewport | HTTP | Ancho doc. | Overflow | Img. rotas | Alt ausente | Errores JS |','|---|---:|---:|---:|---|---:|---:|---:|',...rows,'','## Errores de consola (diagnóstico)',...(consoleDiagnostics.length?consoleDiagnostics.map((e,i)=>'- '+e.module+' / '+(e.viewport??'sin viewport')+' px — '+e.type+' — '+e.text+' — origen: '+e.origin+' — URL: '+(e.url||'no disponible')+' — línea: '+(e.lineNumber??'n/d')+' — columna: '+(e.columnNumber??'n/d')):['- Ninguno registrado.']),'','## Incidencias',...(failures.length?failures.map(x=>'- '+x):['- Ninguna en controles automatizados.']),'','## Límites','- La comprobación de M7 valida URL, HTTP y carga del frame; no simula pulsar Play ni certifica la reproducción completa del video.','- Los errores de consola se conservan en JSON y Markdown con texto, tipo, URL, línea y columna disponibles; se clasifican como local, externo/otro o sin ubicación. Son diagnósticos y no bloquean automáticamente por posibles embeds externos.','- Detección de elementos enfocables no sustituye prueba manual de teclado, lector de pantalla ni auditoría WCAG.','- La prueba cubre mockups M1–M10 y páginas productivas M1–M12, no el sitio productivo completo.'].join('\n')+'\n';
 fs.writeFileSync(path.join(OUTPUT,'report.md'),md);
 console.log('QA '+report.status+': '+results.length+' ejecuciones; '+failures.length+' incidencias.');
 console.log('CONSOLE_DIAGNOSTICS '+JSON.stringify(consoleDiagnostics));
 if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});
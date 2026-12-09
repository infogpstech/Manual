const fs=require('node:fs');
const path=require('node:path');
const {chromium}=require('playwright');
const WIDTHS=[390,768,1366],OUT=path.join(process.cwd(),'resultados-qa-m3');
const failures=[],results=[];
(async()=>{
 fs.mkdirSync(OUT,{recursive:true});
 const browser=await chromium.launch({headless:true});
 try{
  for(const width of WIDTHS){
   const page=await browser.newPage({viewport:{width,height:1000},deviceScaleFactor:1});
   const pageErrors=[],consoleErrors=[];
   page.on('pageerror',e=>pageErrors.push(e.message));
   page.on('console',m=>{if(m.type()==='error')consoleErrors.push(m.text());});
   try{
    const response=await page.goto('http://127.0.0.1:4173/modulos/modulo3.html',{waitUntil:'networkidle',timeout:60000});
    if(response?.status()!==200)failures.push(`${width}px: HTTP ${response?.status()}`);
    await page.locator('.accordion').evaluateAll(buttons=>buttons.forEach(button=>{
     button.classList.add('active');button.setAttribute('aria-expanded','true');
     const panel=button.nextElementSibling;if(panel?.classList.contains('panel'))panel.style.display='block';
    }));
    await page.locator('img').evaluateAll(images=>images.forEach(img=>{img.loading='eager';}));
    await page.evaluate(async()=>Promise.all(Array.from(document.images).map(img=>img.decode().catch(()=>null))));
    const m=await page.evaluate(()=>{
     const pair=document.querySelector('.m3-battery-diagram-pair');
     const series=document.querySelector('img[src*="m3_baterias_serie_fuente"]');
     const parallel=document.querySelector('img[src*="m3_baterias_paralelo_fuente"]');
     const photoComposite=document.querySelector('.m3-battery-photo-composite img');
     const photoCompositeCount=document.querySelectorAll('.m3-battery-photo-composite img').length;
     const photoCompositeSourceCount=Array.from(document.querySelectorAll('img')).filter(img=>(img.getAttribute('src')||'').includes('m1_inspeccion_de_vehiculo_8.png')).length;
     const interiorGallery=document.querySelector('.m3-interior-gallery');
     const interiorImages=interiorGallery?Array.from(interiorGallery.querySelectorAll('img')):[];
     const exteriorStack=document.querySelector('.inspection-image-stack');
     const exteriorFigures=exteriorStack?Array.from(exteriorStack.querySelectorAll('figure')):[];
     const voltageVisuals=document.querySelector('.m3-voltage-visuals');
     const voltageOrder=voltageVisuals?Array.from(voltageVisuals.querySelectorAll(':scope > figure img')).map(img=>(img.getAttribute('src')||'').split('/').pop()):[];
     const voltageGridColumns=voltageVisuals?getComputedStyle(voltageVisuals).gridTemplateColumns.split(' ').filter(Boolean).length:0;
     const testerGrid=voltageVisuals?.querySelector('.m3-tester-photo-pair');
     const testerWithinVoltage=!!testerGrid;
     const testerGridColumns=testerGrid?getComputedStyle(testerGrid).gridTemplateColumns.split(' ').filter(Boolean).length:0;
     const after=(a,b)=>!!(a&&b&&(a.compareDocumentPosition(b)&Node.DOCUMENT_POSITION_FOLLOWING));
     const columns=pair?getComputedStyle(pair).gridTemplateColumns.split(' ').filter(Boolean).length:0;
     const flow=document.querySelector('.m3-process-flow');
     const flowSteps=flow?Array.from(flow.querySelectorAll('.m3-process-flow__step')):[];
     const flowBadges=flowSteps.map(step=>step.querySelector('.m3-process-flow__number')?.textContent.trim()||'');
     const flowColumns=flow?getComputedStyle(flow).gridTemplateColumns.split(' ').filter(Boolean).length:0;
     const flowBadgeOverflow=flowSteps.some(step=>{const badge=step.querySelector('.m3-process-flow__number');return badge&&badge.scrollWidth>badge.clientWidth;});
     const procedureColumns=document.querySelector('.procedure-steps>li')?getComputedStyle(document.querySelector('.procedure-steps>li')).gridTemplateColumns.split(' ').filter(Boolean).length:0;
     const requiredIgnition=['m3_freno_estacionamiento.webp','m3_cambio_manual_velocidades.webp','m3_selector_cambios.webp','m3_pedal_freno_arranque.webp','m3_giro_llave_y_testigos1.jpg','m3_giro_llave_y_testigos2.jpg','m3_boton_start_stop.webp','m1_inspeccion_de_vehiculo_7.png'];
     const ignitionImages=requiredIgnition.map(src=>{const found=Array.from(document.querySelectorAll('img')).filter(img=>(img.getAttribute('src')||'').includes(src));return {src,count:found.length,loaded:found.length===1&&found[0].complete&&found[0].naturalWidth>0,alt:found[0]?.getAttribute('alt')||''};});
     const startInstall=document.getElementById('m3-inicio-procedimiento-instalacion');
     const preinstall=document.getElementById('m3-consideraciones-preinstalacion');
     const preinstallAfter=!!(startInstall&&preinstall&&(startInstall.compareDocumentPosition(preinstall)&Node.DOCUMENT_POSITION_FOLLOWING));
     const keyRows=Array.from(document.querySelectorAll('.m3-key-position-table tbody tr')).map(row=>row.innerText.trim());
     const figures=pair?Array.from(pair.querySelectorAll('figure')):[];
     const images=Array.from(document.images);
     const compositeCaption=photoComposite?.closest('figure')?.querySelector('figcaption')?.textContent.trim()||'';
     const exteriorOrder=exteriorFigures.map(figure=>figure.querySelector('img')?.getAttribute('src')||'');
     const exteriorVertical=exteriorFigures.length===2&&exteriorFigures[1].getBoundingClientRect().top>exteriorFigures[0].getBoundingClientRect().bottom-2;
     return {pairCount:document.querySelectorAll('.m3-battery-diagram-pair').length,
      seriesFirst:after(series,parallel),parallelBeforePhotos:after(parallel,photoComposite),
      pairContainsBoth:!!(pair&&pair.contains(series)&&pair.contains(parallel)),pairColumns:columns,figureCount:figures.length,
      seriesCaption:series?.closest('figure')?.querySelector('figcaption')?.textContent.trim()||'',
      parallelCaption:parallel?.closest('figure')?.querySelector('figcaption')?.textContent.trim()||'',
      photoCompositeCount,photoCompositeSourceCount,photoCompositeLoaded:!!photoComposite&&photoComposite.complete&&photoComposite.naturalWidth>0,compositeCaption,
      interiorImageCount:interiorImages.length,interiorColumns:interiorGallery?getComputedStyle(interiorGallery).gridTemplateColumns.split(' ').filter(Boolean).length:0,
      exteriorFigureCount:exteriorFigures.length,exteriorOrder,exteriorVertical,exteriorHintCount:document.querySelectorAll('.inspection-image-pair-hint').length,
      voltageOrder,voltageGridColumns,testerWithinVoltage,testerGridColumns,
      flowStepCount:flowSteps.length,flowBadges,flowColumns,flowBadgeOverflow,procedureColumns,ignitionImages,preinstallAfter,keyRows,
      imageCount:images.length,brokenImages:images.filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.getAttribute('src')),
      missingAlt:images.filter(x=>{const alt=x.getAttribute('alt');const decorative=alt===''&&x.classList.contains('warning-icon');return !x.hasAttribute('alt')||(!decorative&&!alt.trim());}).map(x=>x.getAttribute('src')),
      overflow:document.documentElement.scrollWidth>innerWidth,documentWidth:document.documentElement.scrollWidth,viewportWidth:innerWidth};
    });
    if(m.pairCount!==1||!m.pairContainsBoth||m.figureCount!==2||!m.seriesFirst||!m.parallelBeforePhotos)failures.push(`${width}px: orden/agrupación incorrectos`);
    if(m.pairColumns!==2)failures.push(`${width}px: diagramas de batería no están en dos columnas (${m.pairColumns})`);
    if(m.photoCompositeCount!==1||m.photoCompositeSourceCount!==1||!m.photoCompositeLoaded||!m.parallelBeforePhotos||
       !m.compositeCaption.includes('serie')||!m.compositeCaption.includes('paralelo'))failures.push(`${width}px: composición de fotos de baterías ausente/duplicada o fuera de orden ${JSON.stringify({count:m.photoCompositeCount,sourceCount:m.photoCompositeSourceCount,loaded:m.photoCompositeLoaded,caption:m.compositeCaption})}`);
    if(m.interiorImageCount!==4||m.interiorColumns!==2)failures.push(`${width}px: galería interior no conserva cuatro recursos en 2 columnas`);
    if(m.exteriorFigureCount!==2||!m.exteriorVertical||m.exteriorHintCount!==0||!m.exteriorOrder[0]?.includes('m1_inspeccion_de_vehiculo_21.png')||!m.exteriorOrder[1]?.includes('m1_inspeccion_de_vehiculo_22.png'))failures.push(`${width}px: vistas exteriores no coinciden con el orden vertical de la fuente`);
    if(JSON.stringify(m.voltageOrder)!==JSON.stringify(['m3_indicador_voltaje_tablero_fuente.png','m3_accesorio_toma_12_24v_fuente.png','m3_toma_encendedor_fuente.jpeg'])||!m.testerWithinVoltage||m.voltageGridColumns!==2||m.testerGridColumns!==2)failures.push(`${width}px: secuencia de voltaje incorrecta ${JSON.stringify({order:m.voltageOrder,columns:m.voltageGridColumns,tester:m.testerWithinVoltage})}`);
    const expectedFlow=['INICIO','01','02','03','04','05','06','FIN'];
    if(m.flowStepCount!==8||JSON.stringify(m.flowBadges)!==JSON.stringify(expectedFlow))failures.push(`${width}px: mapa conceptual incompleto o fuera de orden ${JSON.stringify(m.flowBadges)}`);
    if(m.flowColumns!==(width>1100?8:1))failures.push(`${width}px: distribución incorrecta del mapa (${m.flowColumns} columnas)`);
    if(m.flowBadgeOverflow)failures.push(`${width}px: el texto de un nodo del mapa se desborda`);
    if(m.procedureColumns!==(width<=700?1:2))failures.push(`${width}px: los pasos de encendido no se apilan correctamente (${m.procedureColumns} columnas)`);
    if(m.ignitionImages.some(x=>x.count!==1||!x.loaded||!x.alt.trim()))failures.push(`${width}px: faltan figuras de encendido o no cargan ${JSON.stringify(m.ignitionImages)}`);
    if(!m.preinstallAfter||m.keyRows.length!==4)failures.push(`${width}px: orden de preinstalación o tabla de posiciones incorrecto`);
    if(!m.seriesCaption.includes('serie')||!m.parallelCaption.includes('paralelo'))failures.push(`${width}px: captions de diagramas incompletos`);
    if(m.brokenImages.length||m.missingAlt.length)failures.push(`${width}px: imágenes rotas/alt ausente ${JSON.stringify({broken:m.brokenImages,missingAlt:m.missingAlt})}`);
    if(m.overflow)failures.push(`${width}px: overflow horizontal`);
    if(pageErrors.length||consoleErrors.length)failures.push(`${width}px: errores JS/consola ${JSON.stringify({pageErrors,consoleErrors})}`);
    results.push({width,...m,pageErrors,consoleErrors});
    await page.screenshot({path:path.join(OUT,`m3-batteries-${width}.png`),fullPage:true});
   }catch(e){failures.push(`${width}px: ${e.message}`);results.push({width,error:e.message,pageErrors,consoleErrors});}
   finally{await page.close();}
  }
 }finally{await browser.close();}
 const report={generatedAt:new Date().toISOString(),viewports:WIDTHS,executions:results.length,failures:failures.length,status:failures.length?'FAIL':'PASS',failureDetails:failures,results};
 fs.writeFileSync(path.join(OUT,'report.json'),JSON.stringify(report,null,2));
 console.log(`QA M3 baterías ${report.status}: ${report.executions} viewports, ${report.failures} incidencias.`);
 if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});

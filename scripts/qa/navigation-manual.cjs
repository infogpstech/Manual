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
  for(const width of [360,768,1366]){
   const page=await browser.newPage({viewport:{width,height:900}});
   const errors=[];page.on('pageerror',e=>errors.push(e.message));
   const response=await page.goto('http://127.0.0.1:4173/index.html',{waitUntil:'networkidle',timeout:60000});
   record('index HTTP '+width,response?.status()===200,String(response?.status()));
   await page.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
   const toc=await page.locator('#manual-toc .toc-group').count();
   const links=await page.locator('#manual-toc a[href]').count();
   const warnings=await page.locator('#manual-toc .toc-load-warning').count();
   record('TOC carga 12 módulos '+width,toc===12,'grupos='+toc);
   record('TOC enlaces generados '+width,links>=11,'enlaces='+links);
   record('TOC sin avisos de carga '+width,warnings===0,'avisos='+warnings);
   if(width<=850){
    const toggle=page.locator('#manual-nav-toggle');
    await toggle.click();
    const m3SubLinks=page.locator('#manual-toc .toc-sublist a[href]');
    const m3SubData=await m3SubLinks.evaluateAll(links=>links.map(a=>({href:a.getAttribute('href'),id:new URL(a.href,location.href).hash.slice(1),label:a.textContent.trim()})));
    const m3SourceData=await page.evaluate(async()=>{const response=await fetch('/modulos/modulo3.html');const html=await response.text();const doc=new DOMParser().parseFromString(html,'text/html');return [...doc.querySelectorAll('.panel h2[id][data-toc-label],.panel h3[id][data-toc-label],.panel h4[id][data-toc-label]')].map(h=>({id:h.id,label:h.dataset.tocLabel}));});
    const sourceIds=new Set(m3SourceData.map(item=>item.id));
    const headingSubData=m3SubData.filter(item=>sourceIds.has(item.id));
    const accordionSubData=m3SubData.filter(item=>!sourceIds.has(item.id));
    const uniqueM3Ids=new Set(m3SubData.map(item=>item.id));
    const m3SubMatches=headingSubData.length===m3SourceData.length&&headingSubData.every((item,index)=>item.id===m3SourceData[index].id&&item.label===m3SourceData[index].label);
    record('Sub-TOC M3 genera encabezados fuente y 2 acordeones',m3SubData.length===m3SourceData.length+2&&accordionSubData.length===2,'enlaces='+m3SubData.length+', encabezados='+headingSubData.length+', acordeones='+accordionSubData.length);
    record('Sub-TOC M3 conserva IDs únicos, orden y etiquetas fuente',m3SubMatches&&uniqueM3Ids.size===m3SubData.length,JSON.stringify({ids:uniqueM3Ids.size,source:m3SourceData.length,headings:headingSubData.length}));
    const selectedM3Index=width===360?0:m3SubData.length-1;
    const selectedM3=m3SubData[selectedM3Index];
    if(selectedM3){
     await m3SubLinks.nth(selectedM3Index).click();
     await page.waitForFunction(id=>location.pathname.endsWith('/modulos/modulo3.html')&&location.hash==='#'+id&&!!document.getElementById(id)&&document.getElementById(id).getBoundingClientRect().height>0&&document.getElementById(id).closest('.panel')?.style.display==='block'&&document.activeElement?.id===id&&document.querySelector('#manual-sidebar')?.getAttribute('aria-hidden')==='true',selectedM3.id,{timeout:15000});
     const m3Deep=await page.evaluate(id=>{const sidebar=document.querySelector('#manual-sidebar'),toggle=document.querySelector('#manual-nav-toggle');return {path:location.pathname,hash:location.hash,headingVisible:!!document.getElementById(id)&&document.getElementById(id).getBoundingClientRect().height>0,panelOpen:document.getElementById(id)?.closest('.panel')?.style.display==='block',focusId:document.activeElement?.id||'',focusInsideSidebar:sidebar?.contains(document.activeElement)||false,sidebarHidden:sidebar?.getAttribute('aria-hidden')==='true'&&!sidebar.classList.contains('is-open'),toggleExpanded:toggle?.getAttribute('aria-expanded')};},selectedM3.id);
     record('Sublink M3 cierra drawer y enfoca destino '+(selectedM3Index+1),m3Deep.path.endsWith('/modulos/modulo3.html')&&m3Deep.hash==='#'+selectedM3.id&&m3Deep.headingVisible&&m3Deep.panelOpen&&m3Deep.focusId===selectedM3.id&&!m3Deep.focusInsideSidebar&&m3Deep.sidebarHidden&&m3Deep.toggleExpanded==='false',JSON.stringify(m3Deep));
     await page.goto('http://127.0.0.1:4173/index.html',{waitUntil:'networkidle',timeout:60000});
     await page.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
     await toggle.click();
    }else{
     record('Sublink M3 abre panel y enfoca destino '+(selectedM3Index+1),false,'No existe el sublink esperado');
    }
    record('Menú móvil abre y expone estado ARIA',await toggle.getAttribute('aria-expanded')==='true'&&await page.locator('#manual-sidebar').getAttribute('aria-hidden')==='false');
    const searchInput=page.locator('#manual-search-input');
    await page.waitForFunction(()=>document.querySelector('#manual-search-input')?.disabled===false&&document.activeElement?.id==='manual-search-input',{timeout:5000});
    record('Buscador es el primer foco del menú',await searchInput.evaluate(el=>el===document.activeElement));
    record('Foco inicial permanece dentro del menú',await page.evaluate(()=>document.activeElement?.closest('#manual-sidebar')!==null));
    const first=searchInput,last=page.locator('#manual-sidebar a[href]').last();
    await last.focus();await page.keyboard.press('Tab');
    record('Tab envuelve al buscador',await first.evaluate(el=>el===document.activeElement));
    await first.focus();await page.keyboard.press('Shift+Tab');
    record('Shift+Tab envuelve al último enlace',await last.evaluate(el=>el===document.activeElement));
    await searchInput.fill('microfono');
    await page.waitForFunction(()=>document.querySelectorAll('#manual-search-results li').length>0,{timeout:15000});
    const searchHrefs=await page.locator('#manual-search-results a[href]').evaluateAll(links=>links.map(link=>link.getAttribute('href')));
    record('Búsqueda sin tildes encuentra contenido',searchHrefs.length>0,'resultados='+searchHrefs.length);
    record('Resultado enlaza a sección del manual',searchHrefs.some(href=>/modulo2\.html#tema-m2-/.test(href)),searchHrefs.join(' | '));
    await searchInput.fill('qzxv-no-existe-ux109');
    await page.waitForFunction(()=>document.querySelector('#manual-search-status')?.textContent.includes('No se encontraron'),{timeout:15000});
    record('Búsqueda sin coincidencias informa estado',await page.locator('#manual-search-status').innerText().then(t=>t.includes('No se encontraron')));
    await searchInput.fill('');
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
  const desktopReturnPage=await browser.newPage({viewport:{width:1366,height:900}});
  const desktopReturnErrors=[];
  desktopReturnPage.on('pageerror',e=>desktopReturnErrors.push(e.message));
  const desktopIndexResponse=await desktopReturnPage.goto('http://127.0.0.1:4173/index.html',{waitUntil:'networkidle',timeout:60000});
  record('Índice desktop inicial HTTP',desktopIndexResponse?.status()===200,String(desktopIndexResponse?.status()));
  await desktopReturnPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
  const desktopBefore=await desktopReturnPage.evaluate(()=>{const sidebar=document.querySelector('#manual-sidebar'),rect=sidebar?.getBoundingClientRect(),style=sidebar?getComputedStyle(sidebar):null,toc=document.querySelector('#manual-toc');return {display:style?.display||'',visibility:style?.visibility||'',ariaHidden:sidebar?.getAttribute('aria-hidden'),width:Math.round(rect?.width||0),groups:toc?.querySelectorAll('.toc-group').length||0,links:toc?.querySelectorAll('a[href]').length||0,busy:toc?.getAttribute('aria-busy')};});
  const sidebarInitiallyVisible=desktopBefore.display!=='none'&&desktopBefore.visibility!=='hidden'&&desktopBefore.width>0&&desktopBefore.ariaHidden!=='true';
  record('Sidebar visible en índice desktop inicial',sidebarInitiallyVisible&&desktopBefore.groups===12&&desktopBefore.links>=11&&desktopBefore.busy==='false',JSON.stringify(desktopBefore));
  const desktopModuleLink=desktopReturnPage.locator('#manual-toc a[href*="modulo1.html#"]').first();
  await desktopModuleLink.click();
  await desktopReturnPage.waitForURL('**/modulos/modulo1.html#tema-m1-1',{timeout:15000});
  await desktopReturnPage.waitForFunction(()=>{const b=document.querySelector('#tema-m1-1');return !!b&&b.getAttribute('aria-expanded')==='true'&&b.nextElementSibling?.style.display==='block';},{timeout:15000});
  const desktopBack=desktopReturnPage.locator('a[href="../index.html"]').first();
  record('M1 ofrece retorno al índice en escritorio',await desktopBack.count()>0);
  await desktopBack.click();
  await desktopReturnPage.waitForURL('**/index.html',{timeout:15000});
  await desktopReturnPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
  const desktopAfter=await desktopReturnPage.evaluate(()=>{const sidebar=document.querySelector('#manual-sidebar'),rect=sidebar?.getBoundingClientRect(),style=sidebar?getComputedStyle(sidebar):null,toc=document.querySelector('#manual-toc');return {path:location.pathname,display:style?.display||'',visibility:style?.visibility||'',ariaHidden:sidebar?.getAttribute('aria-hidden'),width:Math.round(rect?.width||0),groups:toc?.querySelectorAll('.toc-group').length||0,links:toc?.querySelectorAll('a[href]').length||0,busy:toc?.getAttribute('aria-busy'),pageWidth:document.documentElement.scrollWidth,viewport:innerWidth};});
  const sidebarVisibleAfterReturn=desktopAfter.display!=='none'&&desktopAfter.visibility!=='hidden'&&desktopAfter.width>0&&desktopAfter.ariaHidden!=='true';
  record('Retorno desktop conserva sidebar y TOC',desktopAfter.path.endsWith('/index.html')&&sidebarVisibleAfterReturn&&desktopAfter.groups===12&&desktopAfter.links>=11&&desktopAfter.busy==='false'&&desktopAfter.pageWidth<=desktopAfter.viewport+1,JSON.stringify(desktopAfter));
  record('Retorno desktop sin excepciones JS',desktopReturnErrors.length===0,desktopReturnErrors.join(' | '));
  await desktopReturnPage.screenshot({path:path.join(OUT,'index-return-desktop-1366.png'),fullPage:true});
  await desktopReturnPage.close();
  const zoomPage=await browser.newPage({viewport:{width:390,height:844}});
  const zoomErrors=[];
  zoomPage.on('pageerror',e=>zoomErrors.push(e.message));
  const m1Response=await zoomPage.goto('http://127.0.0.1:4173/modulos/modulo1.html',{waitUntil:'networkidle',timeout:60000});
  record('M1 herramientas page HTTP',m1Response?.status()===200,String(m1Response?.status()));
  const toolsAccordion=zoomPage.locator('button.accordion[aria-controls="m1-herramientas-equipamiento"]');
  await toolsAccordion.click();
  await zoomPage.waitForFunction(()=>{const b=document.querySelector('button.accordion[aria-controls="m1-herramientas-equipamiento"]');const p=document.querySelector('#m1-herramientas-equipamiento');return b?.getAttribute('aria-expanded')==='true'&&p?.style.display==='block';},{timeout:15000});
  record('M1 abre el panel de herramientas y equipamiento',await toolsAccordion.getAttribute('aria-expanded')==='true'&&await zoomPage.locator('#m1-herramientas-equipamiento[role="region"][aria-labelledby="m1-tools-heading"]').count()===1);
  await toolsAccordion.click();
  const m3Response=await zoomPage.goto('http://127.0.0.1:4173/modulos/modulo3.html',{waitUntil:'networkidle',timeout:60000});
  record('M3 formulario page HTTP',m3Response?.status()===200,String(m3Response?.status()));
  const receptionAccordion=zoomPage.locator('button.accordion[aria-controls="m1_inspeccion_de_vehiculo"]');
  await receptionAccordion.click();
  const formAccordion=zoomPage.locator('button.accordion[aria-controls="m3-formularios-recepcion"]');
  await formAccordion.waitFor({state:'visible',timeout:15000});
  await formAccordion.scrollIntoViewIfNeeded();
  await formAccordion.click();
  await zoomPage.waitForFunction(()=>{const a=document.querySelector('a.image-zoom-link[href="../assets/images/m3_formato_orden_trabajo_recepcion.webp"]');const r=a?.getBoundingClientRect(),s=a?getComputedStyle(a):null;return !!a&&r.width>0&&r.height>0&&s.display!=='none'&&s.visibility!=='hidden'&&s.opacity!=='0'&&a.innerText.trim()==='Ver formulario ampliado';},{timeout:15000});
  const zoomLink=zoomPage.locator('a.image-zoom-link[href="../assets/images/m3_formato_orden_trabajo_recepcion.webp"]');
  record('M3 ofrece enlace de ampliación',await zoomLink.count()===1);
  const zoomAttrs=await zoomLink.evaluate(a=>({target:a.target,rel:a.rel,aria:a.getAttribute('aria-label'),text:a.innerText.trim(),tabIndex:a.tabIndex}));
  record('Enlace ampliado accesible y seguro',zoomAttrs.target==='_blank'&&zoomAttrs.rel.includes('noopener')&&zoomAttrs.rel.includes('noreferrer')&&zoomAttrs.tabIndex===0&&zoomAttrs.text==='Ver formulario ampliado'&&(!zoomAttrs.aria||zoomAttrs.aria.includes(zoomAttrs.text)),JSON.stringify(zoomAttrs));
  await zoomPage.screenshot({path:path.join(OUT,'m3-form-zoom-link-390.png'),fullPage:true});
  const popupPromise=zoomPage.waitForEvent('popup');
  await zoomLink.click();
  const zoomPopup=await popupPromise;
  await zoomPopup.waitForLoadState('load');
  const originalImage=await zoomPopup.evaluate(()=>({url:location.href,contentType:document.contentType,width:document.images[0]?.naturalWidth||0,height:document.images[0]?.naturalHeight||0}));
  record('Formulario original abre en pestaña nueva',originalImage.url.endsWith('/assets/images/m3_formato_orden_trabajo_recepcion.webp')&&originalImage.contentType==='image/webp'&&originalImage.width===1200&&originalImage.height===1031,JSON.stringify(originalImage));
  record('Enlace ampliado sin errores JS',zoomErrors.length===0,zoomErrors.join(' | '));
  await zoomPopup.close();
  await zoomPage.close();
  const routePage=await browser.newPage({viewport:{width:390,height:844}});
  const routeErrors=[];routePage.on('pageerror',e=>routeErrors.push(e.message));
  for(let number=1;number<=12;number++){
   const response=await routePage.goto('http://127.0.0.1:4173/modulos/modulo'+number+'.html#tema-m'+number+'-1',{waitUntil:'networkidle',timeout:60000});
   await routePage.waitForFunction(n=>{const b=document.querySelector('#tema-m'+n+'-1');return !!b&&b.getAttribute('aria-expanded')==='true';},number,{timeout:30000});
   const state=await routePage.evaluate(n=>{const b=document.querySelector('#tema-m'+n+'-1');const p=b?.nextElementSibling;return {button:!!b,expanded:b?.getAttribute('aria-expanded')==='true',panel:p?.style.display==='block',url:location.pathname+location.hash};},number);
   record('Deep link M'+number+' HTTP',response?.status()===200,String(response?.status()));
   record('Deep link M'+number+' abre acordeón y conserva hash',state.button&&state.expanded&&state.panel&&state.url.endsWith('/modulos/modulo'+number+'.html#tema-m'+number+'-1'),state.url);
   const pagination=await routePage.evaluate(n=>{const nav=document.querySelector('.module-pagination'),prev=nav?.querySelector('.module-pagination__link--previous'),next=nav?.querySelector('.module-pagination__link--next'),top=nav?.querySelector('.module-pagination__link--top');return {inMain:nav?.parentElement?.tagName==='MAIN',outsideAccordion:!!nav&&!nav.closest('.panel'),previousText:prev?.textContent.trim()||'',previousHref:prev?.getAttribute('href')||'',nextText:next?.textContent.trim()||'',nextHref:next?.getAttribute('href')||'',topText:top?.textContent.trim()||'',topHref:top?.getAttribute('href')||'',oldControls:document.querySelectorAll('.back-to-top').length};},number);
   record('Navegación final M'+number+' dentro del contenido',pagination.inMain&&pagination.outsideAccordion);
   record('Anterior M'+number+' correcto',number===1?!pagination.previousHref:pagination.previousText==='Anterior'&&pagination.previousHref==='modulo'+(number-1)+'.html',JSON.stringify(pagination));
   record('Siguiente M'+number+' correcto',number===12?!pagination.nextHref:pagination.nextText==='Siguiente'&&pagination.nextHref==='modulo'+(number+1)+'.html',JSON.stringify(pagination));
   record('Volver al inicio M'+number+' label corto',pagination.topText==='Volver al inicio'&&pagination.topHref==='#inicio-modulo');
   record('Controles antiguos retirados M'+number,pagination.oldControls===0,'restantes='+pagination.oldControls);
   await routePage.screenshot({path:path.join(OUT,'deep-link-m'+number+'-390.png'),fullPage:true});
  }
  record('Sin excepciones JS en enlaces profundos M1–M12',routeErrors.length===0,routeErrors.join(' | '));
  await routePage.goto('http://127.0.0.1:4173/modulos/modulo5.html',{waitUntil:'networkidle',timeout:60000});
  await routePage.locator('.module-pagination__link--next').click();
  await routePage.waitForURL('**/modulos/modulo6.html',{timeout:15000});
  record('Siguiente navega M5 → M6',new URL(routePage.url()).pathname.endsWith('/modulos/modulo6.html'));
  await routePage.locator('.module-pagination__link--previous').click();
  await routePage.waitForURL('**/modulos/modulo5.html',{timeout:15000});
  record('Anterior navega M6 → M5',new URL(routePage.url()).pathname.endsWith('/modulos/modulo5.html'));
  await routePage.close();
  const returnPage=await browser.newPage({viewport:{width:1366,height:900}});
  const returnErrors=[];returnPage.on('pageerror',e=>returnErrors.push(e.message));
  for(let number=1;number<=12;number++){
   const response=await returnPage.goto('http://127.0.0.1:4173/modulos/modulo'+number+'.html',{waitUntil:'networkidle',timeout:60000});
   const back=returnPage.locator('a[href="../index.html"]').first();
   const backState=await back.evaluate(a=>({href:a.getAttribute('href'),text:a.textContent.trim(),visible:a.getBoundingClientRect().width>0&&a.getBoundingClientRect().height>0}));
   record('Volver al Índice M'+number+' apunta al portal',response?.status()===200&&await back.count()===1&&backState.href==='../index.html'&&backState.text.toLowerCase().includes('volver al índice principal')&&backState.visible,JSON.stringify(backState));
   if(number===1){
    const topCount=await returnPage.locator('a[href="#inicio-modulo"]').count();
    record('M1 conserva un enlace de volver al inicio tras normalizar navegación',topCount===1,'count='+topCount);
   }
   await back.click();
   await returnPage.waitForURL('**/index.html',{timeout:15000});
   await returnPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
   record('Retorno al índice desde M'+number,new URL(returnPage.url()).pathname.endsWith('/index.html'));
  }
  record('Retorno al índice sin excepciones JS M1–M12',returnErrors.length===0,returnErrors.join(' | '));
  await returnPage.close();
  const deepPage=await browser.newPage({viewport:{width:390,height:844}});
  const deepResponse=await deepPage.goto('http://127.0.0.1:4173/modulos/modulo3.html#tema-m3-1',{waitUntil:'networkidle',timeout:60000});
  await deepPage.waitForFunction(()=>document.activeElement?.id==='tema-m3-1'&&document.querySelector('#tema-m3-1')?.getAttribute('aria-expanded')==='true'&&document.querySelector('#tema-m3-1')?.nextElementSibling?.style.display==='block',{timeout:15000});
  const state=await deepPage.evaluate(()=>{const button=document.querySelector('#tema-m3-1'),panel=button?.nextElementSibling,sidebar=document.querySelector('#manual-sidebar');return {ready:document.readyState==='complete',buttonFound:!!button,expanded:button?.getAttribute('aria-expanded')==='true',panelOpen:panel?.style.display==='block',focusId:document.activeElement?.id||'',sidebarHidden:sidebar?.getAttribute('aria-hidden')==='true'};});
  record('Acceso directo M3 HTTP',deepResponse?.status()===200,String(deepResponse?.status()));
  record('Acceso directo M3 expande y enfoca destino',state.ready&&state.buttonFound&&state.expanded&&state.panelOpen&&state.focusId==='tema-m3-1'&&state.sidebarHidden,JSON.stringify(state));
  await deepPage.reload({waitUntil:'networkidle'});
  await deepPage.waitForFunction(()=>document.activeElement?.id==='tema-m3-1'&&document.querySelector('#tema-m3-1')?.getAttribute('aria-expanded')==='true',{timeout:15000});
  record('Recarga conserva hash y restaura foco',new URL(deepPage.url()).hash==='#tema-m3-1'&&await deepPage.locator('#tema-m3-1').evaluate(el=>el===document.activeElement));
  await deepPage.locator('#manual-nav-toggle').click();
  const sameModuleLink=deepPage.locator('#manual-toc .toc-sublist a[href$="#m3-inicio-procedimiento-instalacion"]').first();
  await sameModuleLink.click();
  await deepPage.waitForFunction(()=>location.hash==='#m3-inicio-procedimiento-instalacion'&&document.activeElement?.id==='m3-inicio-procedimiento-instalacion',{timeout:15000});
  await deepPage.goBack();
  await deepPage.waitForFunction(()=>location.hash==='#tema-m3-1'&&document.activeElement?.id==='tema-m3-1',{timeout:15000});
  record('Atrás restaura hash y foco',new URL(deepPage.url()).hash==='#tema-m3-1'&&await deepPage.locator('#tema-m3-1').evaluate(el=>el===document.activeElement));
  await deepPage.goForward();
  await deepPage.waitForFunction(()=>location.hash==='#m3-inicio-procedimiento-instalacion'&&document.activeElement?.id==='m3-inicio-procedimiento-instalacion',{timeout:15000});
  record('Adelante restaura hash y foco',new URL(deepPage.url()).hash==='#m3-inicio-procedimiento-instalacion'&&await deepPage.locator('#m3-inicio-procedimiento-instalacion').evaluate(el=>el===document.activeElement));
  const persistedBeforeOpen=await deepPage.evaluate(()=>JSON.parse(sessionStorage.getItem('manual-sidebar-context-v1')||'{}'));
  record('El tema activo se persiste por href y hash',persistedBeforeOpen.lastLinkHref?.endsWith('/modulo3.html#m3-inicio-procedimiento-instalacion')&&persistedBeforeOpen.lastSectionId==='m3-inicio-procedimiento-instalacion',JSON.stringify(persistedBeforeOpen));
  await deepPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false'&&document.querySelector('#manual-search-input')?.disabled===false,{timeout:30000});
  await deepPage.locator('#manual-nav-toggle').click();
  await deepPage.waitForFunction(()=>document.querySelector('#manual-sidebar')?.classList.contains('is-open')&&document.querySelector('#manual-toc a[aria-current="location"]')?.getAttribute('href')?.endsWith('#m3-inicio-procedimiento-instalacion')&&document.activeElement?.id==='manual-search-input',{timeout:10000});
  const restoredContext=await deepPage.evaluate(()=>{const sidebar=document.querySelector('#manual-sidebar'),active=sidebar?.querySelector('a[aria-current="location"]'),search=document.querySelector('#manual-search-input'),r=active?.getBoundingClientRect(),s=sidebar?.getBoundingClientRect();return {href:active?.getAttribute('href')||'',activeLinkFocused:document.activeElement===active,searchInputFocused:document.activeElement===search,searchInputDisabled:search?.disabled??null,visible:!!r&&!!s&&r.top>=s.top-1&&r.bottom<=s.bottom+1,scrollTop:sidebar?.scrollTop||0};});
  record('Reabrir panel restaura y destaca el tema activo',restoredContext.visible&&restoredContext.href.endsWith('#m3-inicio-procedimiento-instalacion')&&restoredContext.searchInputFocused,JSON.stringify(restoredContext));
  await deepPage.reload({waitUntil:'networkidle'});
  await deepPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
  await deepPage.locator('#manual-nav-toggle').click();
  await deepPage.waitForFunction(()=>document.querySelector('#manual-sidebar')?.classList.contains('is-open')&&document.querySelector('#manual-toc a[aria-current="location"]')?.getAttribute('href')?.endsWith('#m3-inicio-procedimiento-instalacion'),{timeout:10000});
  record('Recarga conserva el tema contextual',await deepPage.locator('#manual-toc a[aria-current="location"]').getAttribute('href').then(h=>h.endsWith('#m3-inicio-procedimiento-instalacion')));
  await deepPage.locator('#manual-nav-toggle').click();
  await deepPage.locator('#manual-nav-toggle').click();
  const sidebarBounds=await deepPage.locator('#manual-sidebar').boundingBox();
  const viewport=deepPage.viewportSize();
  const backdropX=Math.min(viewport.width-8,Math.ceil((sidebarBounds.x+sidebarBounds.width+viewport.width)/2));
  await deepPage.mouse.click(backdropX,Math.floor(viewport.height/2));
  const outsideState=await deepPage.evaluate(()=>{const sidebar=document.querySelector('#manual-sidebar'),toggle=document.querySelector('#manual-nav-toggle'),active=document.activeElement;return {sidebarHidden:sidebar?.getAttribute('aria-hidden')==='true'&&!sidebar.classList.contains('is-open'),toggleExpanded:toggle?.getAttribute('aria-expanded'),focusOnToggle:active===toggle,focusInsideSidebar:sidebar?.contains(active)||false,focusTag:active?.tagName||'',focusId:active?.id||''};});
  record('Clic en backdrop cierra drawer y restaura foco al toggle',outsideState.sidebarHidden&&outsideState.toggleExpanded==='false'&&outsideState.focusOnToggle&&!outsideState.focusInsideSidebar,JSON.stringify({sidebarBounds,backdropX,...outsideState}));
  await deepPage.screenshot({path:path.join(OUT,'deep-link-m3-390.png'),fullPage:true});
  await deepPage.close();
  const searchPage=await browser.newPage({viewport:{width:390,height:844}});
  const searchErrors=[];searchPage.on('pageerror',e=>searchErrors.push(e.message));
  await searchPage.goto('http://127.0.0.1:4173/index.html',{waitUntil:'networkidle',timeout:60000});
  await searchPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:30000});
  await searchPage.locator('#manual-nav-toggle').click();
  await searchPage.locator('#manual-search-input').fill('microfono');
  await searchPage.waitForSelector('#manual-search-results a[href*="modulo2.html#"]',{timeout:15000});
  const searchLayout=await searchPage.evaluate(()=>{const sidebar=document.querySelector('#manual-sidebar'),input=document.querySelector('#manual-search-input'),results=document.querySelector('#manual-search-results');const a=sidebar.getBoundingClientRect(),b=input.getBoundingClientRect(),c=results.getBoundingClientRect();return {sidebarVisible:getComputedStyle(sidebar).display!=='none',inputVisible:b.width>0&&b.height>0,resultsVisible:c.width>0&&c.height>0,inputWithinSidebar:b.left>=a.left-1&&b.right<=a.right+1,resultsWithinSidebar:c.left>=a.left-1&&c.right<=a.right+1,noPageOverflow:document.documentElement.scrollWidth<=innerWidth+1,noResultsOverflow:results.scrollWidth<=results.clientWidth+1,resultCount:results.querySelectorAll('li').length};});
  record('Buscador y resultados caben en drawer móvil',searchLayout.sidebarVisible&&searchLayout.inputVisible&&searchLayout.resultsVisible&&searchLayout.inputWithinSidebar&&searchLayout.resultsWithinSidebar&&searchLayout.noPageOverflow&&searchLayout.noResultsOverflow&&searchLayout.resultCount<=8,JSON.stringify(searchLayout));
  await searchPage.screenshot({path:path.join(OUT,'search-open-390.png')});
  await searchPage.locator('#manual-search-results a[href*="modulo2.html#"]').first().click();
  await searchPage.waitForFunction(()=>location.pathname.endsWith('/modulos/modulo2.html')&&location.hash.startsWith('#tema-m2-'),{timeout:15000});
  await searchPage.waitForFunction(()=>{const b=document.querySelector(location.hash);return !!b&&b.getAttribute('aria-expanded')==='true'&&b.nextElementSibling?.style.display==='block';},{timeout:15000});
  const searchNav=await searchPage.evaluate(()=>({path:location.pathname,hash:location.hash,expanded:document.querySelector(location.hash)?.getAttribute('aria-expanded')==='true',panel:document.querySelector(location.hash)?.nextElementSibling?.style.display==='block'}));
  record('Resultado de búsqueda navega desde portada a M2',searchNav.path.endsWith('/modulos/modulo2.html')&&/^#tema-m2-/.test(searchNav.hash),JSON.stringify(searchNav));
  record('Resultado de búsqueda expande acordeón destino',searchNav.expanded&&searchNav.panel);
  record('Búsqueda sin excepciones JS',searchErrors.length===0,searchErrors.join(' | '));
  await searchPage.screenshot({path:path.join(OUT,'search-results-390.png'),fullPage:true});
  await searchPage.close();
  const failurePage=await browser.newPage({viewport:{width:390,height:844}});
  await failurePage.route('**/modulos/modulo4.html',route=>route.abort());
  await failurePage.goto('http://127.0.0.1:4173/index.html',{waitUntil:'networkidle',timeout:60000});
  await failurePage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false'&&document.querySelector('#manual-toc .toc-load-warning[role="status"]'),{timeout:30000});
  const failureNotice=await failurePage.locator('#manual-toc .toc-load-warning[role="status"]').innerText();
  record('Error de carga del índice se comunica con role=status',failureNotice.includes('No se pudieron cargar')&&failureNotice.includes('4'),failureNotice);
  await failurePage.close();



  const ariaPage=await browser.newPage({viewport:{width:1366,height:900}});
  for(const moduleNumber of [6,7,10]){
   const response=await ariaPage.goto('http://127.0.0.1:4173/modulos/modulo'+moduleNumber+'.html',{waitUntil:'networkidle',timeout:60000});
   const ariaResult=await ariaPage.evaluate(()=>{
    const buttons=Array.from(document.querySelectorAll('.accordion'));
    const ids=new Set();
    const issues=[];
    for(const [index,button] of buttons.entries()){
     const panel=button.nextElementSibling;
     const id=panel?.id||'';
     const expanded=button.getAttribute('aria-expanded');
     const wasOpen=expanded==='true';
     if(button.type!=='button')issues.push('botón '+(index+1)+' type='+button.type);
     if(!panel||!panel.classList.contains('panel'))issues.push('panel adyacente ausente '+(index+1));
     if(!id)issues.push('panel sin ID '+(index+1));
     if(id&&ids.has(id))issues.push('ID duplicado '+id);
     if(id)ids.add(id);
     if(button.getAttribute('aria-controls')!==id)issues.push('aria-controls incorrecto '+(index+1));
     if(expanded!==String(button.classList.contains('active')))issues.push('aria-expanded inicial desincronizado '+(index+1));
     if(!panel)continue;
     button.click();
     const opened=button.getAttribute('aria-expanded')==='true'&&button.classList.contains('active')&&panel.style.display==='block';
     if(!opened)issues.push('no abre correctamente '+(index+1));
     button.click();
     const restored=button.getAttribute('aria-expanded')===String(wasOpen)&&button.classList.contains('active')===wasOpen&&(wasOpen?panel.style.display==='block':panel.style.display==='none');
     if(!restored)issues.push('no restaura estado '+(index+1));
    }
    return {count:buttons.length,uniqueIds:ids.size,issues};
   });
   const expectedCount=moduleNumber===6?7:moduleNumber===7?6:3;
   record('M'+moduleNumber+' relaciones ARIA y toggle runtime',response?.status()===200&&ariaResult.count===expectedCount&&ariaResult.uniqueIds===expectedCount&&ariaResult.issues.length===0,JSON.stringify({status:response?.status(),expectedCount,...ariaResult}));
  }
  await ariaPage.close();

  const autoPage=await browser.newPage({viewport:{width:390,height:844}});
  const autoErrors=[];
  autoPage.on('pageerror',e=>autoErrors.push(e.message));
  await autoPage.goto('http://127.0.0.1:4173/modulos/modulo1.html',{waitUntil:'networkidle',timeout:60000});
  const autoFirst=autoPage.locator('.accordion').nth(0);
  const autoSecond=autoPage.locator('.accordion').nth(1);
  const autoThird=autoPage.locator('.accordion').nth(2);
  await autoFirst.click();
  await autoPage.waitForTimeout(250);
  record('Autoavance no abre el siguiente al hacer clic',await autoSecond.getAttribute('aria-expanded')==='false');
  const autoInitial=await autoPage.evaluate(()=>({hash:location.hash,focusId:document.activeElement?.id||''}));
  const autoGeometry=await autoFirst.evaluate(button=>({bottom:button.nextElementSibling.getBoundingClientRect().bottom,viewport:innerHeight}));
  const autoThreshold=autoGeometry.viewport-Math.min(160,Math.max(80,autoGeometry.viewport*.15));
  await autoPage.mouse.wheel(0,Math.max(80,autoGeometry.bottom-autoThreshold+20));
  await autoPage.waitForFunction(()=>document.querySelectorAll('.accordion')[1]?.getAttribute('aria-expanded')==='true',{timeout:15000});
  const autoOpened=await autoPage.evaluate(()=>({first:document.querySelectorAll('.accordion')[0].getAttribute('aria-expanded'),second:document.querySelectorAll('.accordion')[1].getAttribute('aria-expanded'),third:document.querySelectorAll('.accordion')[2].getAttribute('aria-expanded'),firstPanel:document.querySelectorAll('.accordion')[0].nextElementSibling.style.display,secondPanel:document.querySelectorAll('.accordion')[1].nextElementSibling.style.display,hash:location.hash,focusId:document.activeElement?.id||''}));
  record('Autoavance abre el siguiente al llegar al final',autoOpened.first==='true'&&autoOpened.second==='true'&&autoOpened.firstPanel==='block'&&autoOpened.secondPanel==='block',JSON.stringify(autoOpened));
  record('Autoavance conserva foco y hash',autoOpened.hash===autoInitial.hash&&autoOpened.focusId===autoInitial.focusId,JSON.stringify({before:autoInitial,after:autoOpened}));
  await autoPage.waitForTimeout(250);
  record('Un gesto no abre paneles en cascada',autoOpened.third==='false'&&await autoThird.getAttribute('aria-expanded')==='false');
  await autoPage.mouse.wheel(0,-180);
  await autoPage.waitForTimeout(200);
  record('Scroll ascendente no abre el siguiente tema',await autoThird.getAttribute('aria-expanded')==='false');
  await autoSecond.click();
  await autoPage.mouse.wheel(0,220);
  await autoPage.waitForTimeout(250);
  record('Cerrar el panel activo desarma el autoavance',await autoSecond.getAttribute('aria-expanded')==='false'&&await autoThird.getAttribute('aria-expanded')==='false');
  await autoSecond.click();
  await autoThird.click();
  record('Apertura manual sigue funcionando después del autoavance',await autoThird.getAttribute('aria-expanded')==='true');
  record('Autoavance sin excepciones JS',autoErrors.length===0,autoErrors.join(' | '));
  await autoPage.close();

  const hashAutoPage=await browser.newPage({viewport:{width:390,height:844}});
  const hashAutoErrors=[];
  hashAutoPage.on('pageerror',e=>hashAutoErrors.push(e.message));
  await hashAutoPage.goto('http://127.0.0.1:4173/modulos/modulo1.html#tema-m1-1',{waitUntil:'networkidle',timeout:60000});
  await hashAutoPage.waitForFunction(()=>document.querySelector('#tema-m1-1')?.getAttribute('aria-expanded')==='true'&&document.querySelector('#tema-m1-1')?.nextElementSibling?.style.display==='block',{timeout:15000});
  await hashAutoPage.waitForTimeout(500);
  const hashAutoInitial=await hashAutoPage.evaluate(()=>({hash:location.hash,next:document.querySelectorAll('.accordion')[1]?.getAttribute('aria-expanded')}));
  record('Hash programático no abre prematuramente el siguiente panel',hashAutoInitial.hash==='#tema-m1-1'&&hashAutoInitial.next==='false',JSON.stringify(hashAutoInitial));
  const hashPanelGeometry=await hashAutoPage.locator('#tema-m1-1').evaluate(button=>({bottom:button.nextElementSibling.getBoundingClientRect().bottom,viewport:innerHeight}));
  const hashThreshold=hashPanelGeometry.viewport-Math.min(160,Math.max(80,hashPanelGeometry.viewport*.15));
  await hashAutoPage.mouse.wheel(0,Math.max(80,hashPanelGeometry.bottom-hashThreshold+20));
  await hashAutoPage.waitForFunction(()=>document.querySelectorAll('.accordion')[1]?.getAttribute('aria-expanded')==='true',{timeout:15000});
  record('Autoavance tras hash requiere scroll del usuario y conserva hash',await hashAutoPage.evaluate(()=>location.hash==='#tema-m1-1'));
  record('Hash autoavance sin excepciones JS',hashAutoErrors.length===0,hashAutoErrors.join(' | '));
  await hashAutoPage.close();

  const keyboardAutoPage=await browser.newPage({viewport:{width:1366,height:900}});
  const keyboardAutoErrors=[];
  keyboardAutoPage.on('pageerror',e=>keyboardAutoErrors.push(e.message));
  await keyboardAutoPage.goto('http://127.0.0.1:4173/modulos/modulo4.html',{waitUntil:'networkidle',timeout:60000});
  const keyboardFirst=keyboardAutoPage.locator('.accordion').nth(0);
  const keyboardSecond=keyboardAutoPage.locator('.accordion').nth(1);
  await keyboardFirst.click();
  let keyboardAdvanced=false;
  let previousScrollY=await keyboardAutoPage.evaluate(()=>window.scrollY);
  let scrollProgress=false;
  // M4 contiene procedimientos largos; recorrer el panel completo sin asumir una altura fija.
  for(let i=0;i<24&&!keyboardAdvanced;i++){
    await keyboardAutoPage.keyboard.press('PageDown');
    await keyboardAutoPage.waitForTimeout(160);
    const state=await keyboardAutoPage.evaluate(()=>({y:window.scrollY,max:document.documentElement.scrollHeight-window.innerHeight}));
    if(state.y>previousScrollY) scrollProgress=true;
    previousScrollY=state.y;
    keyboardAdvanced=await keyboardSecond.getAttribute('aria-expanded')==='true';
    if(state.y>=state.max&&!keyboardAdvanced) break;
  }
  record('PageDown permite avanzar al siguiente acordeón',keyboardAdvanced,'segundo='+await keyboardSecond.getAttribute('aria-expanded')+'; scroll='+scrollProgress+'; y='+previousScrollY);
  record('Autoavance por teclado sin excepciones JS',keyboardAutoErrors.length===0,keyboardAutoErrors.join(' | '));
  await keyboardAutoPage.close();


  for(const width of [390,768,1366]){
    const mockPage=await browser.newPage({viewport:{width,height:900}});
    const mockErrors=[],externalRequests=[];
    mockPage.on('pageerror',e=>mockErrors.push(e.message));
    mockPage.on('request',r=>{if(!r.url().startsWith('http://127.0.0.1:4173/'))externalRequests.push(r.url());});
    await mockPage.goto('http://127.0.0.1:4173/documentos/gestion/mockups/Mockup_Editorial_M1-M12.html',{waitUntil:'networkidle',timeout:60000});
    const mockLayout=await mockPage.evaluate(()=>{
      const table=document.querySelector('.table-scroll');
      const sequence=document.querySelector('.image-sequence');
      return {
        h1:document.querySelectorAll('h1').length,
        accordions:document.querySelectorAll('.accordion').length,
        panels:document.querySelectorAll('.accordion + .panel').length,
        pageWidth:document.documentElement.scrollWidth,
        viewportWidth:innerWidth,
        tableClient:table?.clientWidth||0,
        tableScroll:table?.scrollWidth||0,
        sequenceClient:sequence?.clientWidth||0,
        sequenceScroll:sequence?.scrollWidth||0
      };
    });
    record('Mockup editorial estructura semántica '+width,mockLayout.h1===1&&mockLayout.accordions===3&&mockLayout.panels===3,JSON.stringify(mockLayout));
    record('Mockup editorial sin desbordamiento de página '+width,mockLayout.pageWidth<=mockLayout.viewportWidth,JSON.stringify(mockLayout));
    record('Mockup editorial solo usa recursos locales '+width,externalRequests.length===0,externalRequests.join(' | '));
    if(width===390){
      const mockSecond=mockPage.locator('#tema-editorial-2');
      record('Mockup no abre el siguiente tema antes del scroll',await mockSecond.getAttribute('aria-expanded')==='false');
      const mockFirst=mockPage.locator('#tema-editorial-1');
      await mockFirst.click();
      await mockFirst.click();
      await mockPage.waitForTimeout(100);
      record('Mockup activa el panel por toggle manual',await mockFirst.getAttribute('aria-expanded')==='true'&&await mockSecond.getAttribute('aria-expanded')==='false');
      const geometry=await mockFirst.evaluate(button=>({bottom:button.nextElementSibling.getBoundingClientRect().bottom,viewport:innerHeight}));
      const threshold=geometry.viewport-Math.min(160,Math.max(80,geometry.viewport*.15));
      await mockPage.mouse.wheel(0,Math.max(80,geometry.bottom-threshold+20));
      await mockPage.waitForFunction(()=>document.querySelector('#tema-editorial-2')?.getAttribute('aria-expanded')==='true',{timeout:15000});
      record('Mockup demuestra autoavance al final del panel',await mockSecond.getAttribute('aria-expanded')==='true');
      const innerScroll=await mockPage.evaluate(()=>({table:document.querySelector('.table-scroll').scrollWidth>document.querySelector('.table-scroll').clientWidth,sequence:document.querySelector('.image-sequence').scrollWidth>document.querySelector('.image-sequence').clientWidth}));
      record('Tablas desplazables y secuencias de imágenes sin scroll horizontal',innerScroll.table&&!innerScroll.sequence,JSON.stringify(innerScroll));
      const mockThird=mockPage.locator('#tema-editorial-3');
      await mockThird.focus();
      await mockPage.keyboard.press('Enter');
      record('Mockup conserva apertura de acordeón por teclado',await mockThird.getAttribute('aria-expanded')==='true');
    }
    record('Mockup editorial sin excepciones JavaScript '+width,mockErrors.length===0,mockErrors.join(' | '));
    await mockPage.close();
  }

  const slowPage=await browser.newPage({viewport:{width:390,height:844}});
  const slowErrors=[];
  slowPage.on('pageerror',e=>slowErrors.push(e.message));
  await slowPage.route('**/modulos/modulo12.html',async route=>{
   await new Promise(resolve=>setTimeout(resolve,2500));
   await route.continue();
  });
  const slowResponse=await slowPage.goto('http://127.0.0.1:4173/index.html',{waitUntil:'domcontentloaded',timeout:60000});
  record('Índice HTTP durante carga lenta',slowResponse?.status()===200,String(slowResponse?.status()));
  await slowPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='true',{timeout:10000});
  const slowBusyBefore=await slowPage.locator('#manual-toc').getAttribute('aria-busy');
  record('TOC permanece busy durante respuesta lenta',slowBusyBefore==='true','aria-busy='+slowBusyBefore);
  const slowToggle=slowPage.locator('#manual-nav-toggle');
  await slowToggle.click();
  const slowOpen=await slowPage.evaluate(()=>({expanded:document.querySelector('#manual-nav-toggle')?.getAttribute('aria-expanded'),sidebarHidden:document.querySelector('#manual-sidebar')?.getAttribute('aria-hidden'),isOpen:document.querySelector('#manual-sidebar')?.classList.contains('is-open')}));
  record('Drawer abre mientras el TOC sigue cargando',slowOpen.expanded==='true'&&slowOpen.sidebarHidden==='false'&&slowOpen.isOpen,JSON.stringify(slowOpen));
  await slowPage.keyboard.press('Escape');
  const slowClosed=await slowPage.evaluate(()=>({expanded:document.querySelector('#manual-nav-toggle')?.getAttribute('aria-expanded'),sidebarHidden:document.querySelector('#manual-sidebar')?.getAttribute('aria-hidden'),isOpen:document.querySelector('#manual-sidebar')?.classList.contains('is-open'),focusOnToggle:document.activeElement===document.querySelector('#manual-nav-toggle')}));
  record('Escape cierra drawer durante carga y restaura foco',slowClosed.expanded==='false'&&slowClosed.sidebarHidden==='true'&&!slowClosed.isOpen&&slowClosed.focusOnToggle,JSON.stringify(slowClosed));
  await slowPage.waitForFunction(()=>document.querySelector('#manual-toc')?.getAttribute('aria-busy')==='false',{timeout:20000});
  const slowFinal=await slowPage.evaluate(()=>({groups:document.querySelectorAll('#manual-toc .toc-group').length,warnings:document.querySelectorAll('#manual-toc .toc-load-warning').length,busy:document.querySelector('#manual-toc')?.getAttribute('aria-busy'),searchEnabled:document.querySelector('#manual-search-input')?.disabled===false}));
  record('TOC termina tras fetch lento sin avisos',slowFinal.groups===12&&slowFinal.warnings===0&&slowFinal.busy==='false'&&slowFinal.searchEnabled,JSON.stringify(slowFinal));
  record('Carga lenta sin excepciones JS',slowErrors.length===0,slowErrors.join(' | '));
  await slowPage.close();
  const motionPage=await browser.newPage({viewport:{width:1366,height:900}});
  await motionPage.addInitScript(()=>{
   window.__scrollIntoViewCalls=[];
   const nativeScrollIntoView=Element.prototype.scrollIntoView;
   Element.prototype.scrollIntoView=function(options){
    window.__scrollIntoViewCalls.push({id:this.id||'',behavior:options&&typeof options==='object'?options.behavior:undefined,block:options&&typeof options==='object'?options.block:undefined});
    return nativeScrollIntoView.call(this,options);
   };
  });
  for(const mode of ['reduce','no-preference']){
   await motionPage.emulateMedia({reducedMotion:mode});
   const response=await motionPage.goto('http://127.0.0.1:4173/modulos/modulo1.html?motion='+mode+'#inicio-modulo',{waitUntil:'networkidle',timeout:60000});
   await motionPage.waitForFunction(()=>window.__scrollIntoViewCalls?.some(call=>call.id==='inicio-modulo'),{timeout:15000});
   const expected=mode==='reduce'?'auto':'smooth';
   const expectedReduce=mode==='reduce';
   const mediaMatches=await motionPage.waitForFunction(value=>window.matchMedia('(prefers-reduced-motion: reduce)').matches===value,expectedReduce,{timeout:10000}).then(()=>true).catch(()=>false);
   const navigationCall=await motionPage.evaluate(()=>{
    window.__scrollIntoViewCalls.length=0;
    window.dispatchEvent(new HashChangeEvent('hashchange'));
    return {reducedMotion:window.matchMedia('(prefers-reduced-motion: reduce)').matches};
   });
   await motionPage.waitForFunction(()=>window.__scrollIntoViewCalls?.some(call=>call.id==='inicio-modulo'),{timeout:15000});
   const navigationScroll=await motionPage.evaluate(()=>window.__scrollIntoViewCalls.at(-1)||null);
   record('navigateToHash respeta reduced-motion '+mode,response?.status()===200&&mediaMatches&&navigationCall.reducedMotion===expectedReduce&&navigationScroll?.behavior===expected,JSON.stringify({status:response?.status(),expected,mediaMatches,reducedMotion:navigationCall.reducedMotion,call:navigationScroll}));
   const openSectionCall=await motionPage.evaluate(()=>{
    const panel=document.querySelector('.panel[id]');
    if(!panel||typeof window.openSection!=='function')return null;
    window.openSection(panel.id);
    return window.__scrollIntoViewCalls.at(-1)||null;
   });
   record('openSection respeta reduced-motion '+mode,openSectionCall?.behavior===expected,JSON.stringify({expected,call:openSectionCall}));
  }
  await motionPage.close();
 }finally{await browser.close();}
 const report={generatedAt:new Date().toISOString(),browser:'Chromium + Playwright',checks:checks.length,passed:checks.filter(x=>x.pass).length,failed:failures.length,status:failures.length?'FAIL':'PASS',failures,results:checks};
 fs.writeFileSync(path.join(OUT,'report.json'),JSON.stringify(report,null,2));
 fs.writeFileSync(path.join(OUT,'report.md'),['# QA de navegación y teclado','',`- Resultado: **${report.status}**`,`- Comprobaciones: ${report.passed}/${report.checks}`,'','## Resultados',...checks.map(x=>'- '+(x.pass?'PASS':'FAIL')+' — '+x.name+(x.detail?' ('+x.detail+')':'')),'','## Límites','- Smoke test automatizado; no sustituye evaluación manual con lector de pantalla ni auditoría WCAG.'].join('\n')+'\n');
 console.log('NAVEGACIÓN '+report.status+': '+report.passed+'/'+report.checks);
 if(failures.length)process.exitCode=1;
})().catch(e=>{console.error(e);process.exitCode=1;});
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');
const WIDTHS = [390, 768, 1366];
const OUTPUT = path.join(process.cwd(), 'resultados-qa-m12');
const failures = [];
const results = [];
(async () => {
  fs.mkdirSync(OUTPUT, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  try {
    for (const width of WIDTHS) {
      const page = await browser.newPage({ viewport: { width, height: 1000 }, deviceScaleFactor: 1 });
      const pageErrors = [], consoleErrors = [];
      page.on('pageerror', error => pageErrors.push(error.message));
      page.on('console', message => { if (message.type() === 'error') consoleErrors.push(message.text()); });
      try {
        const response = await page.goto('http://127.0.0.1:4173/modulos/modulo12.html', { waitUntil: 'networkidle', timeout: 60000 });
        if (response?.status() !== 200) failures.push(`${width}px: HTTP ${response?.status()}`);
        await page.locator('.accordion').evaluateAll(buttons => buttons.forEach(button => {
          button.classList.add('active'); button.setAttribute('aria-expanded','true');
          const panel=button.nextElementSibling; if(panel?.classList.contains('panel'))panel.style.display='block';
        }));
        await page.locator('img').evaluateAll(images => images.forEach(img => { img.loading='eager'; }));
        await page.evaluate(async()=>Promise.all(Array.from(document.images).map(img=>img.decode().catch(()=>null))));
        const metrics=await page.evaluate(()=>{
          const txt=e=>e?.textContent?.trim()||'';
          const hs=Array.from(document.querySelectorAll('.text-block h2')).map(txt);
          const expected=['01 / Descripción General','02 / Componentes','03 / Información de operación','04 / Instalación','05 / Funciones Básicas','06 / Orden de trabajo'];
          const idx=expected.map(x=>hs.findIndex(y=>y.includes(x)));
          const orderOk=idx.every((v,i)=>v>=0&&(i===0||v>idx[i-1]));
          const h2=x=>Array.from(document.querySelectorAll('h2')).find(n=>txt(n).includes(x));
          const h3=x=>Array.from(document.querySelectorAll('h3')).find(n=>txt(n).includes(x));
          const b=x=>Array.from(document.querySelectorAll('button.accordion')).find(n=>txt(n).includes(x));
          const after=(a,c)=>!!(a&&c&&(a.compareDocumentPosition(c)&Node.DOCUMENT_POSITION_FOLLOWING));
          const h03=h2('03 / Información de operación'),h04=h2('04 / Instalación'),params=document.querySelector('[aria-label="Tabla 4 — Parámetros de operación — Dashcam JC371"]');
          const h47=h3('4.7 Pruebas de funcionamiento'),b46=b('4.6 Instalación'),bV1=b('1. Verificación');
          const h05=h2('05 / Funciones Básicas'),bV4=b('4. Verificación de las cámaras'),b51=b('5.1 Operación');
          const h06=h2('06 / Orden de trabajo'),b52=b('5.2 Funciones'),b61=b('6.1 Registro');
          const ledClasses=['led-red','led-green','led-blue','led-white'];
          const ledPatterns=ledClasses.map(x=>document.querySelectorAll('.led-pattern.'+x).length);
          const ledAriaLabels=document.querySelectorAll('.led-pattern[aria-label]').length;
          const ledAriaHidden=document.querySelectorAll('.led-pattern[aria-hidden="true"]').length;
          const ledWrapper=document.querySelector('div[aria-label*="Estados de los indicadores LED"]');
          const ledTable=ledWrapper?.querySelector('table');
          const ledTableWidth=ledTable?.getBoundingClientRect().width||0;
          const ledWrapperWidth=ledWrapper?.clientWidth||0;
          const ledScrollable=!!(ledWrapper&&ledWrapper.scrollWidth>ledWrapper.clientWidth+2);
          const ledRows=Array.from(document.querySelectorAll('div[aria-label*="Estados de los indicadores LED"] table tbody th[scope="rowgroup"]')).map(txt);
          const duplicateMarkers=Array.from(document.querySelectorAll('.panel p')).some(p=>/①①|②②|③③④④/.test(txt(p)));
          const pairs=Array.from(document.querySelectorAll('.m12-photo-pair'));
          const pairFigures=pairs.map(x=>x.querySelectorAll('figure').length);
          const pairColumns=pairs.map(x=>getComputedStyle(x).gridTemplateColumns.split(' ').filter(Boolean).length);
          const cell=document.querySelector('.m12-cellular-figure');
          const cellImgs=cell?Array.from(cell.querySelectorAll('img')):[];
          const screenImgs=document.querySelectorAll('img[src*="dashcam_3e069ce2677dd5c8"]');
          const deviceImgs=document.querySelectorAll('img[src*="dashcam_fae3a425bd805255"]');
          const phone=cell?.querySelector('.m12-phone-frame img'),phoneWidth=phone?.getBoundingClientRect().width||0;
          const cellCols=cell?getComputedStyle(cell).gridTemplateColumns.split(' ').filter(Boolean).length:0;
          const badOcr=document.body.textContent.includes('XC4000-07405Live VideoG4 Jing Gang Ao Gao Su');
          const imgs=Array.from(document.images);
          return {expected,idx,orderOk,parameterTableAfter03:after(h03,params),parameterTableBefore04:after(params,h04),
            h47After46:after(b46,h47),h47BeforeV1:after(h47,bV1),h05AfterV4:after(bV4,h05),h05Before51:after(h05,b51),
            h06After52:after(b52,h06),h06Before61:after(h06,b61),ledRows,ledPatterns,ledAriaLabels,ledAriaHidden,ledTableWidth,ledWrapperWidth,ledScrollable,duplicateMarkers,
            pairCount:pairs.length,pairFigures,pairColumns,cellularFigureCount:cellImgs.length,screenCount:screenImgs.length,
            deviceCount:deviceImgs.length,phoneNaturalWidth:phone?.naturalWidth||0,phoneRenderedWidth:Math.round(phoneWidth),
            cellularColumns:cellCols,badOcr,imageCount:imgs.length,
            brokenImages:imgs.filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.getAttribute('src')),
            missingAlt:imgs.filter(x=>!x.hasAttribute('alt')||(!x.getAttribute('alt').trim()&&!(x.classList.contains('warning-icon')&&x.closest('.warning-box')?.querySelector('strong')))).map(x=>x.getAttribute('src')),
            documentWidth:document.documentElement.scrollWidth,viewportWidth:innerWidth,overflow:document.documentElement.scrollWidth>innerWidth};
        });
        if(!metrics.orderOk)failures.push(`${width}px: encabezados 01–06 fuera de secuencia ${JSON.stringify(metrics.idx)}`);
        for(const key of ['parameterTableAfter03','parameterTableBefore04','h47After46','h47BeforeV1','h05AfterV4','h05Before51','h06After52','h06Before61'])if(!metrics[key])failures.push(`${width}px: orden/ubicación incorrecta ${key}`);
        if(metrics.ledRows.join('|')!=='Rojo|Verde|Azul|Blanco'||metrics.ledPatterns.some(x=>x===0)||metrics.ledTableWidth<760||(width<=768&&!metrics.ledScrollable))failures.push(`${width}px: tabla LED incorrecta ${JSON.stringify(metrics.ledRows)}`);
        if(metrics.duplicateMarkers)failures.push(`${width}px: marcadores duplicados`);
        if(metrics.pairCount!==2||metrics.pairFigures.some(x=>x!==2))failures.push(`${width}px: pares fotográficos incompletos`);
        const expectedCols=width<=640?1:2;
        if(metrics.pairColumns.some(x=>x!==expectedCols)||metrics.cellularColumns!==expectedCols)failures.push(`${width}px: composición responsive incorrecta`);
        if(metrics.cellularFigureCount!==2||metrics.screenCount!==1||metrics.deviceCount!==1||metrics.badOcr)failures.push(`${width}px: figura celular duplicada/OCR residual`);
        if(metrics.phoneNaturalWidth!==340||metrics.phoneRenderedWidth>340)failures.push(`${width}px: captura ampliada sobre resolución natural`);
        if(metrics.overflow)failures.push(`${width}px: overflow horizontal`);
        if(metrics.brokenImages.length||metrics.missingAlt.length)failures.push(`${width}px: imágenes rotas/alt ausente ${JSON.stringify({broken:metrics.brokenImages,missingAlt:metrics.missingAlt})}`);
        if(pageErrors.length||consoleErrors.length)failures.push(`${width}px: errores JS/consola ${JSON.stringify({pageErrors,consoleErrors})}`);
        results.push({width,...metrics,pageErrors,consoleErrors});
        await page.screenshot({path:path.join(OUTPUT,`m12-${width}.png`),fullPage:true});
      }catch(error){failures.push(`${width}px: ${error.message}`);results.push({width,error:error.message,pageErrors,consoleErrors});}
      finally{await page.close();}
    }
  }finally{await browser.close();}
  const report={generatedAt:new Date().toISOString(),viewports:WIDTHS,executions:results.length,failures:failures.length,status:failures.length?'FAIL':'PASS',failureDetails:failures,results};
  fs.writeFileSync(path.join(OUTPUT,'report.json'),JSON.stringify(report,null,2));
  console.log(`QA M12 ${report.status}: ${report.executions} viewports, ${report.failures} incidencias.`);
  if(failures.length)process.exitCode=1;
})().catch(error=>{console.error(error);process.exitCode=1;});

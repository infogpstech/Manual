const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const WIDTHS = [320, 360, 390, 430, 768, 1024, 1440];
const OUTPUT = path.join(process.cwd(), 'resultados-qa-m3-images');
const failures = [];
const results = [];

(async () => {
  fs.mkdirSync(OUTPUT, { recursive: true });
  fs.mkdirSync(path.join(OUTPUT, 'fuentes'), { recursive: true });
  const browser = await chromium.launch({ headless: true });
  try {
    const sourcePage = await browser.newPage({ viewport: { width: 1366, height: 1200 }, deviceScaleFactor: 1 });
    const sourceResponse = await sourcePage.goto('http://127.0.0.1:4173/documentos/fuentes/manual/manual.html', {
      waitUntil: 'domcontentloaded',
      timeout: 60000
    });
    if (!sourceResponse || sourceResponse.status() !== 200) failures.push('manual.html fuente: HTTP ' + (sourceResponse?.status() ?? 'sin respuesta'));
    else {
      await sourcePage.addStyleTag({ content: '.toolbar{display:none!important;}' });
      for (const pageNumber of [23, 34]) {
        const sourceLocator = sourcePage.locator('#page' + pageNumber + '-div');
        if (await sourceLocator.count() !== 1) {
          failures.push('No existe la página fuente ' + pageNumber);
          continue;
        }
        await sourceLocator.scrollIntoViewIfNeeded();
        await sourceLocator.screenshot({ path: path.join(OUTPUT, 'fuentes', 'manual-' + String(pageNumber).padStart(3, '0') + '.png') });
      }
    }
    await sourcePage.close();

    for (const width of WIDTHS) {
      const page = await browser.newPage({ viewport: { width, height: 1000 }, deviceScaleFactor: 1 });
      const pageErrors = [];
      const consoleErrors = [];
      page.on('pageerror', error => pageErrors.push(error.message));
      page.on('console', message => {
        if (message.type() === 'error') consoleErrors.push(message.text());
      });
      try {
        const response = await page.goto('http://127.0.0.1:4173/modulos/modulo3.html', {
          waitUntil: 'networkidle',
          timeout: 60000
        });
        if (response?.status() !== 200) failures.push(`${width}px: HTTP ${response?.status()}`);

        await page.locator('.accordion').evaluateAll(buttons => buttons.forEach(button => {
          button.classList.add('active');
          button.setAttribute('aria-expanded', 'true');
          const panel = button.nextElementSibling;
          if (panel?.classList.contains('panel')) panel.style.display = 'block';
        }));
        await page.locator('img').evaluateAll(images => images.forEach(image => { image.loading = 'eager'; }));
        await page.evaluate(async () => Promise.all(Array.from(document.images).map(image => image.decode().catch(() => null))));
        await page.waitForFunction(() => Array.from(document.images).every(image => image.complete && image.naturalWidth > 0), undefined, { timeout: 30000 });

        const metrics = await page.evaluate(() => {
          const materials = Array.from(document.querySelectorAll('.img-container.img-m3-materials'));
          const toolPanel = document.querySelector('#m3-herramientas-equipamiento');
          const toolImages = Array.from(document.querySelectorAll('#m3-herramientas-equipamiento .m3-tool-figure img')).map(image => {
            const rect = image.getBoundingClientRect();
            const container = image.closest('.m3-tool-figure')?.getBoundingClientRect();
            return {
              src: (image.getAttribute('src') || '').split('/').pop(),
              loaded: image.complete && image.naturalWidth > 0,
              alt: image.getAttribute('alt') || '',
              width: Math.round(rect.width),
              height: Math.round(rect.height),
              containerWidth: container ? Math.round(container.width) : 0,
              top: Math.round(rect.top + scrollY),
              maxHeight: getComputedStyle(image).maxHeight,
              objectFit: getComputedStyle(image).objectFit,
              dataLayout: image.closest('.m3-tool-figure')?.getAttribute('data-image-layout') || ''
            };
          });
          const functions = Array.from(document.querySelectorAll('.img-container.img-m3-functions'));
          const materialMetrics = materials.map(container => {
            const image = container.querySelector('img');
            const rect = image?.getBoundingClientRect();
            const box = container.getBoundingClientRect();
            return {
              src: image?.getAttribute('src'),
              loaded: !!image && image.complete && image.naturalWidth > 0,
              width: rect ? Math.round(rect.width) : 0,
              height: rect ? Math.round(rect.height) : 0,
              containerWidth: Math.round(box.width),
              maxHeight: image ? getComputedStyle(image).maxHeight : null,
              top: Math.round(box.top + scrollY),
              left: Math.round(box.left)
            };
          });
          const functionMetrics = functions.map(container => {
            const image = container.querySelector('img');
            const rect = image?.getBoundingClientRect();
            const box = container.getBoundingClientRect();
            return {
              src: image?.getAttribute('src'),
              loaded: !!image && image.complete && image.naturalWidth > 0,
              width: rect ? Math.round(rect.width) : 0,
              height: rect ? Math.round(rect.height) : 0,
              containerWidth: Math.round(box.width),
              top: Math.round(box.top + scrollY),
              left: Math.round(box.left)
            };
          });
          const sourceFigures = Array.from(document.querySelectorAll('.m3-source-steps .m3-source-photo')).map(figure => {
            const svg = figure.querySelector('svg');
            const image = svg?.querySelector('image');
            const rect = figure.getBoundingClientRect();
            const style = getComputedStyle(figure);
            return {
              viewBox: svg?.getAttribute('viewBox') || null,
              href: image?.getAttribute('href') || image?.getAttribute('xlink:href') || null,
              width: Math.round(rect.width),
              height: Math.round(rect.height),
              top: Math.round(rect.top + scrollY),
              float: style.float
            };
          });
          const testerFigures = Array.from(document.querySelectorAll('.m3-tester-photo-pair .m3-tester-photo')).map(figure => {
            const img = figure.querySelector('img');
            const rect = figure.getBoundingClientRect();
            return {
              src: img?.getAttribute('src') || null,
              loaded: !!img && img.complete && img.naturalWidth > 0,
              naturalWidth: img?.naturalWidth || 0,
              naturalHeight: img?.naturalHeight || 0,
              width: Math.round(rect.width),
              height: Math.round(rect.height),
              top: Math.round(rect.top + scrollY)
            };
          });
          const testerGrid = document.querySelector('.m3-tester-photo-pair');
          const testerGridStyle = testerGrid ? getComputedStyle(testerGrid) : null;
          const epc = document.querySelector('img.m3-epc-inline-icon');
          const paragraph = epc?.closest('p');
          const epcRect = epc?.getBoundingClientRect();
          const lineHeight = paragraph ? parseFloat(getComputedStyle(paragraph).lineHeight) : 0;
          const docWidth = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
          const contentWidth = document.querySelector('main')?.getBoundingClientRect().width || document.documentElement.clientWidth;
          return {
            viewportWidth: innerWidth,
            documentWidth: docWidth,
            horizontalOverflow: docWidth > innerWidth + 1,
            contentWidth: Math.round(contentWidth),
            toolPanelPresent: !!toolPanel,
            tools: toolImages,
            materials: materialMetrics,
            functions: functionMetrics,
            sourceFigures,
            testerFigures,
            testerGridColumns: testerGridStyle?.gridTemplateColumns || null,
            testerColumnCount: testerGridStyle ? testerGridStyle.gridTemplateColumns.split(' ').filter(Boolean).length : 0,
            epc: epc && epcRect ? {
              count: document.querySelectorAll('img.m3-epc-inline-icon').length,
              loaded: epc.complete && epc.naturalWidth > 0,
              height: Math.round(epcRect.height * 100) / 100,
              lineHeight: Math.round(lineHeight * 100) / 100,
              insideParagraph: !!paragraph,
              hasContainer: !!epc.closest('.img-container')
            } : null,
            brokenImages: Array.from(document.images).filter(image => !image.complete || image.naturalWidth === 0).map(image => image.getAttribute('src')),
            missingAlt: Array.from(document.images).filter(image => !image.hasAttribute('alt')).map(image => image.getAttribute('src'))
          };
        });

        const toolsPage = await browser.newPage({ viewport: { width, height: 1000 }, deviceScaleFactor: 1 });
        const toolsErrors = [];
        toolsPage.on('pageerror', error => toolsErrors.push(error.message));
        const toolsResponse = await toolsPage.goto('http://127.0.0.1:4173/modulos/modulo1.html', { waitUntil: 'networkidle', timeout: 60000 });
        if (toolsResponse?.status() !== 200) failures.push(`M1 herramientas ${width}px: HTTP ${toolsResponse?.status()}`);
        await toolsPage.locator('.accordion').evaluateAll(buttons => buttons.forEach(button => {
          button.classList.add('active'); button.setAttribute('aria-expanded', 'true');
          const panel = button.nextElementSibling; if (panel?.classList.contains('panel')) panel.style.display = 'block';
        }));
        await toolsPage.locator('img').evaluateAll(images => images.forEach(image => { image.loading = 'eager'; }));
        const relocatedTools = await toolsPage.evaluate(async () => {
          const panel = document.querySelector('#m1-herramientas-equipamiento');
          const images = Array.from(panel?.querySelectorAll('.m1-tool-figure img') || []);
          await Promise.all(images.map(image => image.decode().catch(() => null)));
          const tools = images.map(image => {
            const rect=image.getBoundingClientRect(), box=image.closest('.m1-tool-figure')?.getBoundingClientRect();
            return {src:(image.getAttribute('src')||'').split('/').pop(),loaded:image.complete&&image.naturalWidth>0,alt:image.getAttribute('alt')||'',width:Math.round(rect.width),height:Math.round(rect.height),containerWidth:box?Math.round(box.width):0,top:Math.round(rect.top+scrollY),maxHeight:getComputedStyle(image).maxHeight,objectFit:getComputedStyle(image).objectFit,dataLayout:image.closest('.m1-tool-figure')?.getAttribute('data-image-layout')||''};
          });
          const materials=Array.from(panel?.querySelectorAll('.img-container.img-m1-materials')||[]).map(container=>{
            const image=container.querySelector('img'),rect=image?.getBoundingClientRect(),box=container.getBoundingClientRect();
            return {src:image?.getAttribute('src'),loaded:!!image&&image.complete&&image.naturalWidth>0,width:rect?Math.round(rect.width):0,height:rect?Math.round(rect.height):0,containerWidth:Math.round(box.width),top:Math.round(box.top+scrollY),left:Math.round(box.left)};
          });
          const width=Math.max(document.documentElement.scrollWidth,document.body.scrollWidth);
          return {present:!!panel,tools,materials,contentWidth:Math.round(document.querySelector('main')?.getBoundingClientRect().width||document.documentElement.clientWidth),horizontalOverflow:width>innerWidth+1,brokenImages:Array.from(panel?.querySelectorAll('img')||[]).filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.getAttribute('src')),missingAlt:Array.from(panel?.querySelectorAll('img')||[]).filter(i=>!i.hasAttribute('alt')).map(i=>i.getAttribute('src'))};
        });
        Object.assign(metrics,{toolPanelPresent:relocatedTools.present,tools:relocatedTools.tools,materials:relocatedTools.materials,toolsContentWidth:relocatedTools.contentWidth,toolsHorizontalOverflow:relocatedTools.horizontalOverflow,toolsBrokenImages:relocatedTools.brokenImages,toolsMissingAlt:relocatedTools.missingAlt});
        if(toolsErrors.length)failures.push(`M1 herramientas ${width}px: errores JS ${JSON.stringify(toolsErrors)}`);
        if(width===390||width===1440){const panel=toolsPage.locator('#m1-herramientas-equipamiento');if(await panel.count()===1)await panel.screenshot({path:path.join(OUTPUT,`m1-tools-${width}.png`)});else failures.push(`M1 herramientas ${width}px: panel ausente`);}
        await toolsPage.close();

        const expectedTools = [
          'm5_multimetro_digital.svg',
          'm1_herramientas_necesarias_1.png',
          'm1_herramientas_necesarias_2.png',
          'm1_herramientas_necesarias_4.png',
          'm1_herramientas_necesarias_5.png',
          'm1_herramientas_necesarias_6.png',
          'm1_herramientas_necesarias_3.png'
        ];
        if (!metrics.toolPanelPresent || metrics.tools.length !== expectedTools.length ||
            JSON.stringify(metrics.tools.map(image => image.src)) !== JSON.stringify(expectedTools)) {
          failures.push(`${width}px: herramientas ausentes o fuera del orden de la fuente ${JSON.stringify(metrics.tools.map(image => image.src))}`);
        }
        if (metrics.tools.some((image, index, all) =>
          !image.loaded || !image.alt.trim() || image.width <= 0 || image.height <= 0 ||
          image.width > Math.min(560, metrics.toolsContentWidth) || image.containerWidth > Math.min(560, metrics.toolsContentWidth) || image.height > 420 ||
          image.objectFit !== 'contain' || image.dataLayout !== 'static' || (index > 0 && image.top <= all[index - 1].top))) {
          failures.push(`${width}px: figuras de herramientas sin cargar, desproporcionadas o no apiladas ${JSON.stringify(metrics.tools)}`);
        }
        if (metrics.materials.length !== 3) failures.push(`${width}px: se esperaban 3 imágenes de materiales; hay ${metrics.materials.length}`);
        if (metrics.materials.some(image => !image.loaded || image.height > 140 || image.width > metrics.contentWidth || !image.src)) {
          failures.push(`${width}px: materiales sin cargar o fuera de escala ${JSON.stringify(metrics.materials)}`);
        }
        if (metrics.materials.some((image, index, all) => index > 0 && image.top <= all[index - 1].top)) {
          failures.push(`${width}px: materiales no están apilados en filas independientes`);
        }
        if (metrics.functions.length !== 2) failures.push(`${width}px: se esperaban 2 figuras de funciones; hay ${metrics.functions.length}`);
        if (metrics.functions.some(image => !image.loaded || Math.abs(image.width - image.containerWidth) > 2 || image.width > metrics.contentWidth + 1)) {
          failures.push(`${width}px: imágenes 14/15 no ocupan el ancho de su fila ${JSON.stringify(metrics.functions)}`);
        }
        if (metrics.functions.length === 2 && metrics.functions[1].top <= metrics.functions[0].top) {
          failures.push(`${width}px: imágenes 14 y 15 no están en filas distintas`);
        }
        if (!metrics.epc || metrics.epc.count !== 1 || !metrics.epc.loaded || !metrics.epc.insideParagraph ||
            metrics.epc.hasContainer || metrics.epc.height > metrics.epc.lineHeight + 0.5) {
          failures.push(`${width}px: icono EPC no cumple el tamaño inline ${JSON.stringify(metrics.epc)}`);
        }
        if (metrics.sourceFigures.length !== 2 ||
            metrics.sourceFigures.some((figure, index) => !figure.href?.includes('manual023.png') ||
              figure.width <= 0 || figure.height <= 0 ||
              figure.viewBox !== (index === 0 ? '34 349 430 258' : '38 675 430 220'))) {
          failures.push(`${width}px: recortes de recepción no coinciden con las dos fotografías de p.23 ${JSON.stringify(metrics.sourceFigures)}`);
        }
        if (metrics.testerFigures.length !== 2 ||
            !metrics.testerFigures[0].src?.includes('m3_probador_luz_tenue_fuente.png') ||
            !metrics.testerFigures[1].src?.includes('m3_probador_luz_intensa_fuente.png') ||
            metrics.testerFigures.some(figure => !figure.loaded || figure.width <= 0 || figure.height <= 0)) {
          failures.push(`${width}px: fotos originales del probador no coinciden con la secuencia tenue → intensa ${JSON.stringify(metrics.testerFigures)}`);
        }
        if (metrics.testerFigures.length === 2) {
          const [first, second] = metrics.testerFigures;
          if (Math.abs(first.top - second.top) > 2) failures.push(`${width}px: las fotos del probador no comparten fila`);
          if (metrics.testerColumnCount !== 2) failures.push(`${width}px: las fotos del probador no conservan dos columnas (${metrics.testerColumnCount})`);
        }
        if (metrics.toolsHorizontalOverflow) failures.push(`${width}px M1: scroll horizontal`);
        if (metrics.toolsBrokenImages.length || metrics.toolsMissingAlt.length) failures.push(`${width}px M1: imágenes de herramientas rotas o sin alt`);
        if (metrics.horizontalOverflow) failures.push(`${width}px: scroll horizontal ${metrics.documentWidth}>${metrics.viewportWidth}`);
        if (metrics.brokenImages.length || metrics.missingAlt.length) {
          failures.push(`${width}px: imágenes rotas o sin atributo alt ${JSON.stringify({ broken: metrics.brokenImages, missingAlt: metrics.missingAlt })}`);
        }
        if (pageErrors.length || consoleErrors.length) failures.push(`${width}px: errores JS/consola ${JSON.stringify({ pageErrors, consoleErrors })}`);

        if (width === 390 || width === 1440) {
          const receptionSteps = page.locator('.m3-source-steps');
          const testerPair = page.locator('.m3-tester-photo-pair');
          if (await receptionSteps.count() === 1) {
            await receptionSteps.screenshot({ path: path.join(OUTPUT, `m3-reception-${width}.png`) });
          } else failures.push(`${width}px: falta la secuencia visual de recepción`);
          if (await testerPair.count() === 1) {
            await testerPair.screenshot({ path: path.join(OUTPUT, `m3-tester-pair-${width}.png`) });
          } else failures.push(`${width}px: falta la pareja visual del probador`);
        }
        await page.evaluate(() => window.scrollTo(0, 0));
        await page.screenshot({
          path: path.join(OUTPUT, `m3-images-${width}.png`),
          fullPage: true,
          animations: 'disabled'
        });
        results.push({ width, httpStatus: response?.status(), ...metrics, pageErrors, consoleErrors });
      } catch (error) {
        failures.push(`${width}px: ${error.message}`);
        results.push({ width, error: error.message, pageErrors, consoleErrors });
      } finally {
        await page.close();
      }
    }
  } finally {
    await browser.close();
  }

  const report = {
    generatedAt: new Date().toISOString(),
    module: 'M3 reception layout + M1 tools layout',
    viewportWidths: WIDTHS,
    executions: results.length,
    failures: failures.length,
    status: failures.length ? 'FAIL' : 'PASS',
    failureDetails: failures,
    results
  };
  fs.writeFileSync(path.join(OUTPUT, 'report.json'), JSON.stringify(report, null, 2));
  console.log(`QA imágenes M3 ${report.status}: ${results.length} viewports, ${failures.length} incidencias.`);
  if (failures.length) process.exitCode = 1;
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});

const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const OUTPUT = path.join(process.cwd(), 'resultados-qa-m2');
const WIDTHS = [320, 360, 390, 430, 768, 850, 1024, 1440];
const failures = [];
const results = [];

(async () => {
  fs.mkdirSync(OUTPUT, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  try {
    for (const width of WIDTHS) {
      const page = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 1 });
      const pageErrors = [];
      const consoleErrors = [];
      page.on('pageerror', error => pageErrors.push(error.message));
      page.on('console', message => {
        if (message.type() === 'error') consoleErrors.push(message.text());
      });
      try {
        const response = await page.goto('http://127.0.0.1:4173/modulos/modulo2.html', {
          waitUntil: 'networkidle',
          timeout: 60000
        });
        if (response?.status() !== 200) failures.push(`${width}px: HTTP ${response?.status()}`);

        const accordions = page.locator('.accordion');
        const accordionCount = await accordions.count();
        for (let index = 0; index < accordionCount; index++) {
          const accordion = accordions.nth(index);
          if (await accordion.getAttribute('aria-expanded') !== 'true') await accordion.click();
        }

        await page.locator('.m2-peripheral-gallery img').evaluateAll(images => {
          images.forEach(image => { image.loading = 'eager'; });
        });
        await page.waitForFunction(() => {
          const images = Array.from(document.querySelectorAll('.m2-peripheral-gallery img'));
          return images.length === 14 && images.every(image => image.complete && image.naturalWidth > 0);
        }, null, { timeout: 30000 });

        const metrics = await page.evaluate(() => {
          const documentWidth = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
          const galleries = document.querySelectorAll('.m2-peripheral-gallery');
          const figures = document.querySelectorAll('.m2-peripheral-gallery figure.m2-peripheral-figure');
          const images = Array.from(document.querySelectorAll('.m2-peripheral-gallery img')).map(image => ({
            src: image.getAttribute('src'),
            loaded: image.complete && image.naturalWidth > 0,
            alt: image.getAttribute('alt')
          }));
          const caption = document.querySelector('.m2-peripheral-gallery[aria-label="Figura fuente del sensor de temperatura"] figcaption');
          const temperatureText = Array.from(document.querySelectorAll('.text-block p')).find(paragraph =>
            paragraph.textContent.includes('La integración de este periférico requiere un módulo adicional')
          );
          return {
            viewportWidth: innerWidth,
            documentWidth,
            horizontalOverflow: documentWidth > innerWidth + 1,
            accordionCount: document.querySelectorAll('.accordion').length,
            expandedAccordionCount: Array.from(document.querySelectorAll('.accordion')).filter(button => button.getAttribute('aria-expanded') === 'true').length,
            galleryCount: galleries.length,
            figureCount: figures.length,
            images,
            temperatureCaption: caption?.textContent?.trim() || null,
            temperatureTextFound: !!temperatureText
          };
        });

        if (metrics.horizontalOverflow) failures.push(`${width}px: overflow ${metrics.documentWidth}>${metrics.viewportWidth}`);
        if (metrics.accordionCount !== 4 || metrics.expandedAccordionCount !== 4) failures.push(`${width}px: no se expandieron los cuatro acordeones`);
        if (metrics.galleryCount !== 6 || metrics.figureCount !== 14) failures.push(`${width}px: galerías/figuras esperadas 6/14; obtenidas ${metrics.galleryCount}/${metrics.figureCount}`);
        if (metrics.images.length !== 14 || metrics.images.some(image => !image.loaded || !image.alt?.trim())) failures.push(`${width}px: imágenes no cargadas o sin texto alternativo`);
        if (!metrics.temperatureTextFound || !metrics.temperatureCaption?.toLowerCase().includes('requiere el módulo adicional')) failures.push(`${width}px: discrepancia en el texto del sensor de temperatura`);
        if (pageErrors.length) failures.push(`${width}px: errores JavaScript ${pageErrors.join(' | ')}`);
        if (consoleErrors.length) failures.push(`${width}px: errores de consola ${consoleErrors.join(' | ')}`);

        await page.screenshot({ path: path.join(OUTPUT, `m2-${width}.png`), fullPage: true, animations: 'disabled' });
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
    module: 'M2',
    viewportWidths: WIDTHS,
    executions: results.length,
    failures: failures.length,
    status: failures.length ? 'FAIL' : 'PASS',
    failureDetails: failures,
    results
  };
  fs.writeFileSync(path.join(OUTPUT, 'report.json'), JSON.stringify(report, null, 2));
  console.log(`QA M2 ${report.status}: ${results.length} viewports, ${failures.length} incidencias.`);
  if (failures.length) process.exitCode = 1;
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});

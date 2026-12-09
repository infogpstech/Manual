const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const OUTPUT = path.join(process.cwd(), 'resultados-qa-m2');
const WIDTHS = [320, 360, 390, 430, 768, 850, 1024, 1440];
const EXPECTED_GALLERY_COUNT = 7;
const EXPECTED_FIGURE_COUNT = 18;
const EXPECTED_ACCORDION_COUNT = 3;
const EXPECTED_MODEL_OVERVIEW_GROUP_COUNT = 2;
const EXPECTED_MODEL_OVERVIEW_IMAGE_COUNT = 2;
const EXPECTED_PERIPHERAL_ORDER = ['2.3.1. Botón de pánico', '2.3.2. Antena GPS externa', '2.3.3. Servicio de micrófono', '2.3.4. Servicio de parlante', '2.3.5. Buzzer o zumbador', '2.3.6. Sensores de temperatura y nivel de combustible'];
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

        // Forzar carga y decodificación de todas las imágenes del documento, no solo las 18 figuras de galería.
        await page.evaluate(async () => {
          const images = Array.from(document.images);
          images.forEach(image => {
            image.loading = 'eager';
            image.decoding = 'sync';
          });
          await Promise.all(images.map(image => image.decode().catch(() => null)));
        });
        await page.waitForFunction(() => {
          const images = Array.from(document.images);
          return images.length > 0 && images.every(image => image.complete && image.naturalWidth > 0);
        }, { timeout: 30000 });

        // Evidencia enfocada de los dos grupos de modelos GPS.
        if (width === 390 || width === 1440) {
          const modelOverviews = page.locator('.m2-models-overview');
          const modelOverviewCount = await modelOverviews.count();
          if (modelOverviewCount !== EXPECTED_MODEL_OVERVIEW_GROUP_COUNT) {
            failures.push(width + 'px: se esperaban ' + EXPECTED_MODEL_OVERVIEW_GROUP_COUNT + ' grupos estáticos de modelos GPS y se encontraron ' + modelOverviewCount);
          } else {
            for (let index = 0; index < modelOverviewCount; index++) {
              const modelOverview = modelOverviews.nth(index);
              await modelOverview.evaluate(element => element.scrollIntoView({ block: 'center', behavior: 'instant' }));
              await page.screenshot({
                path: path.join(OUTPUT, 'm2-model-overview-' + (index + 1) + '-' + width + '.png'),
                fullPage: false,
                animations: 'disabled'
              });
            }
          }
        }

        // Evidencia enfocada de la sección de micrófono para evitar falsos blancos en capturas fullPage.
        if (width === 390 || width === 1440) {
          const microphoneHeading = page.locator('h3').filter({ hasText: '2.3.3. Servicio de micrófono' }).first();
          if (await microphoneHeading.count() !== 1) {
            failures.push(`${width}px: falta el encabezado del servicio de micrófono`);
          } else {
            await microphoneHeading.evaluate(element => element.scrollIntoView({ block: 'start', behavior: 'instant' }));
            await page.screenshot({ path: path.join(OUTPUT, `m2-microphone-intro-${width}.png`), fullPage: false, animations: 'disabled' });
          }
          const locationHeading = page.locator('h4').filter({ hasText: 'Ubicación y fijación' }).first();
          if (await locationHeading.count() !== 1) {
            failures.push(`${width}px: falta el encabezado de ubicación del micrófono`);
          } else {
            await locationHeading.evaluate(element => element.scrollIntoView({ block: 'start', behavior: 'instant' }));
            await page.screenshot({ path: path.join(OUTPUT, `m2-microphone-location-${width}.png`), fullPage: false, animations: 'disabled' });
          }
        }

        let stickyHeadingLayout = null;
        if (width <= 850) {
          const heading = page.locator('#m2-sensores-temperatura-nivel');
          if (await heading.count() !== 1) {
            failures.push(`${width}px: falta el ancla del encabezado 2.3.6`);
          } else {
            await heading.evaluate(element => element.scrollIntoView({ block: 'start', behavior: 'instant' }));
            await page.waitForTimeout(80);
            stickyHeadingLayout = await page.evaluate(() => {
              const target = document.querySelector('#m2-sensores-temperatura-nivel');
              const toggle = document.querySelector('.manual-nav-toggle');
              if (!target || !toggle || getComputedStyle(toggle).display === 'none') return null;
              const headingRect = target.getBoundingClientRect();
              const toggleRect = toggle.getBoundingClientRect();
              return {
                headingTop: Math.round(headingRect.top),
                toggleBottom: Math.round(toggleRect.bottom),
                gap: Math.round(headingRect.top - toggleRect.bottom),
                togglePosition: getComputedStyle(toggle).position,
                overlap: headingRect.top < toggleRect.bottom + 8
              };
            });
            if (!stickyHeadingLayout || stickyHeadingLayout.overlap) {
              failures.push(`${width}px: el botón sticky «Contenido» se superpone al encabezado 2.3.6 (${JSON.stringify(stickyHeadingLayout)})`);
            }
          }
        }

        const peripheralHeadings = await page.locator('.panel h3').allTextContents();
        const actualPeripheralOrder = peripheralHeadings.filter(text => /^2\.3\.[1-6]\./.test(text.trim())).map(text => text.trim());
        if (JSON.stringify(actualPeripheralOrder) !== JSON.stringify(EXPECTED_PERIPHERAL_ORDER)) {
          failures.push(`${width}px: orden de periféricos incorrecto: ${JSON.stringify(actualPeripheralOrder)}`);
        }

        const panicPanelText = await page.locator('#m2_boton_de_panico').innerText();
        for (const requiredText of ['La integración básica de este periférico', 'entrada negativa de la alerta de pánico', 'Debajo del volante', 'Detrás de una tapa o panel desmontable', 'En la base del asiento', 'Dentro de la consola central']) {
          if (!panicPanelText.includes(requiredText)) failures.push(`${width}px: falta contenido del botón de pánico: ${requiredText}`);
        }
        if (panicPanelText.includes('Configuración de instalación estándar')) {
          failures.push(`${width}px: permanece un bloque de configuración ajeno a la explicación del botón de pánico`);
        }

        const metrics = await page.evaluate(() => {
          const documentWidth = Math.max(document.documentElement.scrollWidth, document.body.scrollWidth);
          const galleries = document.querySelectorAll('.m2-peripheral-gallery');
          const figures = document.querySelectorAll('.m2-peripheral-gallery figure.m2-peripheral-figure');
          const images = Array.from(document.querySelectorAll('.m2-peripheral-gallery img')).map(image => ({
            src: image.getAttribute('src'),
            loaded: image.complete && image.naturalWidth > 0,
            alt: image.getAttribute('alt')
          }));
          const allImages = Array.from(document.images).map(image => {
            const style = getComputedStyle(image);
            const rect = image.getBoundingClientRect();
            return {
              src: image.getAttribute('src'),
              loaded: image.complete && image.naturalWidth > 0,
              alt: image.getAttribute('alt'),
              width: Math.round(rect.width),
              height: Math.round(rect.height),
              display: style.display,
              visibility: style.visibility,
              opacity: style.opacity
            };
          });
          const modelOverviewElements = Array.from(document.querySelectorAll('.m2-models-overview'));
          const modelOverviews = modelOverviewElements.map((element, groupIndex) => {
            const images = Array.from(element.querySelectorAll('img')).map(image => {
              const rect = image.getBoundingClientRect();
              return {
                src: image.getAttribute('src'),
                loaded: image.complete && image.naturalWidth > 0,
                naturalWidth: image.naturalWidth,
                naturalHeight: image.naturalHeight,
                width: Number(rect.width.toFixed(2)),
                height: Number(rect.height.toFixed(2)),
                aspectError: image.naturalWidth && image.naturalHeight && rect.height
                  ? Math.abs((rect.width / rect.height) / (image.naturalWidth / image.naturalHeight) - 1)
                  : null
              };
            });
            return {
              groupIndex,
              clientWidth: element.clientWidth,
              scrollWidth: element.scrollWidth,
              imageCount: images.length,
              inImageSequence: Boolean(element.closest('.image-sequence')),
              images
            };
          });
          const microphoneImages = allImages.filter(image => (image.src || '').includes('m2_microfono_'));
          const caption = document.querySelector('.m2-peripheral-gallery[aria-label="Figura del sensor de temperatura"] figcaption');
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
            allImages,
            allImageCount: allImages.length,
            modelOverviews,
            microphoneImages,
            microphoneImagesVisible: microphoneImages.length >= 4 && microphoneImages.every(image =>
              image.loaded && image.width > 0 && image.height > 0 && image.display !== 'none' &&
              image.visibility !== 'hidden' && Number(image.opacity) > 0
            ),
            temperatureCaption: caption?.textContent?.trim() || null,
            temperatureTextFound: !!temperatureText
          };
        });

        if (metrics.horizontalOverflow) failures.push(`${width}px: overflow ${metrics.documentWidth}>${metrics.viewportWidth}`);
        if (metrics.accordionCount !== EXPECTED_ACCORDION_COUNT || metrics.expandedAccordionCount !== EXPECTED_ACCORDION_COUNT) failures.push(`${width}px: se esperaban ${EXPECTED_ACCORDION_COUNT} acordeones expandidos; obtenidos ${metrics.accordionCount}/${metrics.expandedAccordionCount}`);
        if (metrics.galleryCount !== EXPECTED_GALLERY_COUNT || metrics.figureCount !== EXPECTED_FIGURE_COUNT) failures.push(`${width}px: galerías/figuras esperadas ${EXPECTED_GALLERY_COUNT}/${EXPECTED_FIGURE_COUNT}; obtenidas ${metrics.galleryCount}/${metrics.figureCount}`);
        if (metrics.images.length !== EXPECTED_FIGURE_COUNT || metrics.images.some(image => !image.loaded || !image.alt?.trim())) failures.push(`${width}px: imágenes de galería no cargadas o sin texto alternativo`);
        if (metrics.allImageCount !== metrics.allImages.length || metrics.allImages.some(image => !image.loaded || image.width <= 0 || image.height <= 0)) failures.push(`${width}px: hay imágenes del documento sin cargar o sin dimensiones renderizadas`);
        if (!metrics.modelOverviews || metrics.modelOverviews.length !== EXPECTED_MODEL_OVERVIEW_GROUP_COUNT) failures.push(width + 'px: se requieren dos grupos de modelos GPS');
        if (metrics.modelOverviews && metrics.modelOverviews.some(group => group.imageCount !== EXPECTED_MODEL_OVERVIEW_IMAGE_COUNT)) failures.push(width + 'px: cada grupo debe mostrar exactamente dos imágenes originales');
        if (metrics.modelOverviews && metrics.modelOverviews.some(group => group.scrollWidth > group.clientWidth + 1 || group.inImageSequence)) failures.push(width + 'px: un grupo de modelos tiene scroll interno o fue convertido en secuencia horizontal');
        if (metrics.modelOverviews && metrics.modelOverviews.some(group => group.images.some(image => !image.loaded || image.width <= 0 || image.height <= 0 || image.aspectError === null || image.aspectError > 0.02))) failures.push(width + 'px: las imágenes de modelos no cargan o pierden proporción');
        if (metrics.modelOverviews && ['m1_modelos_de_gps_y_sus_funciones_1.png','m1_modelos_de_gps_y_sus_funciones_2.png','m1_modelos_de_gps_y_sus_funciones_3.png','m1_modelos_de_gps_y_sus_funciones_4.png'].some(file => metrics.modelOverviews.flatMap(group => group.images).filter(image => (image.src || '').includes(file)).length !== 1)) failures.push(width + 'px: cada uno de los cuatro recursos de modelos debe aparecer una sola vez');
        if (!metrics.microphoneImagesVisible) failures.push(`${width}px: una o más figuras del micrófono no son visibles ${JSON.stringify(metrics.microphoneImages)}`);
        if (!metrics.temperatureTextFound || !metrics.temperatureCaption?.toLowerCase().includes('requiere el módulo adicional')) failures.push(`${width}px: discrepancia en el texto del sensor de temperatura`);
        if (pageErrors.length) failures.push(`${width}px: errores JavaScript ${pageErrors.join(' | ')}`);
        if (consoleErrors.length) failures.push(`${width}px: errores de consola ${consoleErrors.join(' | ')}`);

        await page.evaluate(() => window.scrollTo(0, 0));
        await page.screenshot({ path: path.join(OUTPUT, `m2-${width}.png`), fullPage: true, animations: 'disabled' });
        results.push({ width, httpStatus: response?.status(), ...metrics, stickyHeadingLayout, pageErrors, consoleErrors });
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

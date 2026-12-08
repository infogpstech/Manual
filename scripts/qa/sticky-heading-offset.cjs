const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('playwright');

const MODULES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12];
const WIDTHS = [390, 768];
const OUTPUT = path.join(process.cwd(), 'resultados-qa-sticky');
const failures = [];
const results = [];

(async () => {
  fs.mkdirSync(OUTPUT, { recursive: true });
  const browser = await chromium.launch({ headless: true });
  try {
    for (const moduleNumber of MODULES) {
      for (const width of WIDTHS) {
        const page = await browser.newPage({ viewport: { width, height: 900 }, deviceScaleFactor: 1 });
        const pageErrors = [];
        const consoleErrors = [];
        const externalWarnings = [];
        page.on('pageerror', error => pageErrors.push(error.message));
        page.on('console', message => {
          if (message.type() !== 'error') return;
          const text = message.text();
          const isYouTubeComputePressureNotice =
            text.includes('Permissions policy violation: compute-pressure is not allowed in this document.') &&
            page.frames().some(frame => /youtube-nocookie\.com|youtube\.com/.test(frame.url()));
          if (isYouTubeComputePressureNotice) {
            externalWarnings.push({ text, source: message.location().url || 'YouTube iframe' });
          } else {
            consoleErrors.push(text);
          }
        });
        try {
          const response = await page.goto(`http://127.0.0.1:4173/modulos/modulo${moduleNumber}.html`, {
            waitUntil: 'networkidle',
            timeout: 60000
          });
          if (response?.status() !== 200) failures.push(`M${moduleNumber}/${width}px: HTTP ${response?.status()}`);

          await page.locator('.accordion').evaluateAll(buttons => {
            buttons.forEach(button => {
              button.classList.add('active');
              button.setAttribute('aria-expanded', 'true');
              const panel = button.nextElementSibling;
              if (panel?.classList.contains('panel')) panel.style.display = 'block';
            });
          });

          let st907Evidence = null;
          if (moduleNumber === 11) {
            st907Evidence = await page.evaluate(() => {
              const image = document.querySelector('img[src*="st907_referencia_arnes2"]');
              const figure = image?.closest('figure');
              const caption = figure?.querySelector('figcaption')?.textContent?.trim() || '';
              const rowForPin = pin => Array.from(document.querySelectorAll('tr')).find(item => item.cells[0]?.textContent?.trim() === pin);
              const row85 = rowForPin('85');
              const row30 = rowForPin('30');
              const row87a = rowForPin('87a');
              return {
                caption,
                pin85Function: row85?.cells[2]?.textContent?.trim() || null,
                pin30Function: row30?.cells[2]?.textContent?.trim() || null,
                pin87aColor: row87a?.cells[1]?.textContent?.trim() || null,
                pin87aFunction: row87a?.cells[2]?.textContent?.trim() || null,
                hasLiteralSlashN: document.body.textContent.includes(String.fromCharCode(92) + 'n')
              };
            });
            if (!st907Evidence.caption.toLowerCase().includes('pin 87a') ||
                st907Evidence.pin85Function?.toLowerCase().includes('gnd') !== true ||
                st907Evidence.pin85Function.toLowerCase().includes('no se utiliza') ||
                !st907Evidence.pin30Function?.toLowerCase().includes('no se utiliza') ||
                st907Evidence.pin87aColor !== 'Azul' ||
                !st907Evidence.pin87aFunction?.toLowerCase().includes('pdf') ||
                !st907Evidence.pin87aFunction?.toLowerCase().includes('word') ||
                st907Evidence.hasLiteralSlashN) {
              failures.push(`M11/${width}px: evidencia ST-907 incompleta (${JSON.stringify(st907Evidence)})`);
            }
          }

          const headings = page.locator('.manual-layout .container>header h1, main h1, main h2, main h3, main h4');
          const headingCount = await headings.count();
          if (!headingCount) failures.push(`M${moduleNumber}/${width}px: no hay encabezados h2/h3/h4 en main`);
          const headingResults = [];
          for (let index = 0; index < headingCount; index++) {
            const heading = headings.nth(index);
            const label = (await heading.textContent())?.trim().replace(/\s+/g, ' ').slice(0, 120) || `heading-${index + 1}`;
            await heading.evaluate(element => element.scrollIntoView({ block: 'start', behavior: 'instant' }));
            await page.waitForTimeout(25);
            const measurement = await heading.evaluate(element => {
              const toggle = document.querySelector('.manual-nav-toggle');
              if (!toggle || getComputedStyle(toggle).display === 'none') return null;
              const headingRect = element.getBoundingClientRect();
              const toggleRect = toggle.getBoundingClientRect();
              return {
                headingTop: Math.round(headingRect.top),
                toggleBottom: Math.round(toggleRect.bottom),
                gap: Math.round(headingRect.top - toggleRect.bottom),
                scrollMarginTop: getComputedStyle(element).scrollMarginTop
              };
            });
            if (!measurement || measurement.gap < 8) {
              failures.push(`M${moduleNumber}/${width}px «${label}»: gap inferior a 8 px (${JSON.stringify(measurement)})`);
            }
            headingResults.push({ label, ...measurement });
            if (index === 0) {
              await page.screenshot({ path: path.join(OUTPUT, `m${moduleNumber}-${width}.png`), fullPage: false });
            }
          }
          if (pageErrors.length) failures.push(`M${moduleNumber}/${width}px: errores JS ${pageErrors.join(' | ')}`);
          if (consoleErrors.length) failures.push(`M${moduleNumber}/${width}px: errores de consola ${consoleErrors.join(' | ')}`);
          results.push({ module: moduleNumber, width, httpStatus: response?.status(), headingCount, minGap: Math.min(...headingResults.map(item => item.gap)), headings: headingResults, st907Evidence, pageErrors, consoleErrors, externalWarnings });
        } catch (error) {
          failures.push(`M${moduleNumber}/${width}px: ${error.message}`);
          results.push({ module: moduleNumber, width, error: error.message, pageErrors, consoleErrors });
        } finally {
          await page.close();
        }
      }
    }
  } finally {
    await browser.close();
  }

  const report = {
    generatedAt: new Date().toISOString(),
    modules: MODULES,
    viewportWidths: WIDTHS,
    executions: results.length,
    headingsTested: results.reduce((total, item) => total + (item.headingCount || 0), 0),
    failures: failures.length,
    status: failures.length ? 'FAIL' : 'PASS',
    failureDetails: failures,
    results
  };
  fs.writeFileSync(path.join(OUTPUT, 'report.json'), JSON.stringify(report, null, 2));
  console.log(`QA sticky ${report.status}: ${report.executions} páginas, ${report.headingsTested} encabezados, ${report.failures} incidencias, ${results.reduce((total, item) => total + (item.externalWarnings?.length || 0), 0)} avisos externos documentados.`);
  if (failures.length) process.exitCode = 1;
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});

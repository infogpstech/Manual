'use strict';

const fs = require('node:fs');
const path = require('node:path');
const csstree = require('css-tree');

const sourcePath = path.join(process.cwd(), 'assets/css/style.css');
const outputDir = path.join(process.cwd(), 'qa-css');
fs.mkdirSync(outputDir, { recursive: true });

const css = fs.readFileSync(sourcePath, 'utf8');
const diagnostics = [];
let declarationsChecked = 0;
let declarationsSkippedForVariables = 0;
let ast;

try {
  ast = csstree.parse(css, {
    positions: true,
    onParseError(error) {
      diagnostics.push({
        kind: 'parse',
        line: error.line || error.loc?.line || null,
        column: error.column || error.loc?.column || null,
        message: error.message || String(error)
      });
    }
  });
} catch (error) {
  diagnostics.push({
    kind: 'parse-fatal',
    line: error.line || error.loc?.line || null,
    column: error.column || error.loc?.column || null,
    message: error.message || String(error)
  });
}

if (ast) {
  csstree.walk(ast, {
    visit: 'Declaration',
    enter(node) {
      // Custom properties intentionally accept arbitrary token streams.
      if (node.property.startsWith('--')) return;
      const valueText = csstree.generate(node.value);
      // css-tree's lexer cannot resolve var() references; parsing still validates their token structure.
      if (/\bvar\s*\(/i.test(valueText)) {
        declarationsSkippedForVariables += 1;
        return;
      }
      declarationsChecked += 1;
      const match = csstree.lexer.matchProperty(node.property, node.value);
      if (match && match.error) {
        diagnostics.push({
          kind: 'property-value',
          property: node.property,
          value: valueText,
          line: node.loc?.start?.line || null,
          column: node.loc?.start?.column || null,
          message: match.error.message || match.error.rawMessage || 'Valor incompatible con la gramática CSS conocida'
        });
      }
    }
  });
}

const report = {
  source: 'assets/css/style.css',
  engine: 'css-tree parser + CSS lexer',
  declarationsChecked,
  declarationsSkippedForVariables,
  errors: diagnostics,
  errorCount: diagnostics.length,
  status: diagnostics.length === 0 ? 'PASS' : 'FAIL'
};

fs.writeFileSync(path.join(outputDir, 'report.json'), JSON.stringify(report, null, 2) + '\n');
const summary = [
  'source=assets/css/style.css',
  'engine=css-tree parser + CSS lexer',
  'declarationsChecked=' + declarationsChecked,
  'declarationsSkippedForVariables=' + declarationsSkippedForVariables,
  'errors=' + diagnostics.length,
  'status=' + report.status,
  ...diagnostics.map(item => {
    const location = item.line ? ':' + item.line + (item.column ? ':' + item.column : '') : '';
    const subject = item.property ? ' [' + item.property + ': ' + item.value + ']' : '';
    return item.kind + location + subject + ' ' + item.message;
  })
].join('\n') + '\n';
fs.writeFileSync(path.join(outputDir, 'summary.txt'), summary);
process.stdout.write(summary);
if (diagnostics.length) process.exitCode = 1;

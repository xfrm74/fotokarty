#!/usr/bin/env node
// PDF na A4 pro každou kartu do tisk/. Potřebuje pandoc a Playwright s Chromiem.
// Použití: node scripts/tisk.js [číslo ...]   Skončí chybou, když karta přeteče stranu.
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const koren = path.resolve(__dirname, '..');

const css = `@page{size:A4;margin:10mm}
body{font:9.6pt/1.35 system-ui,Helvetica,Arial,sans-serif;margin:0;color:#111}
h1{font-size:16pt;margin:0 0 2px}h2{font-size:11pt;margin:7px 0 2px;border-bottom:1px solid #999;break-after:avoid}
p{margin:2px 0}ul,ol{margin:2px 0;padding-left:16px}
.kresby{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:5px;margin:5px 0}
.kresby img{width:100%;height:auto;box-sizing:border-box;border:1px solid #ccc;border-radius:6px}
h3{font-size:9.6pt;margin:4px 0 1px;break-after:avoid}
.text{columns:2;column-gap:7mm}table{border-collapse:collapse;width:100%}td{border:1px solid #bbb;padding:1px 5px}thead{display:none}`;

(async () => {
  const chci = process.argv.slice(2);
  const karty = fs.readdirSync(path.join(koren, 'karty')).filter(f => f.endsWith('.md') && (!chci.length || chci.includes(f.slice(0, 3))));
  fs.mkdirSync(path.join(koren, 'tisk'), { recursive: true });
  const b = await chromium.launch(), p = await b.newPage();
  let chyby = 0;
  for (const f of karty.sort()) {
    const md = fs.readFileSync(path.join(koren, 'karty', f), 'utf8').replace(/^---\n[\s\S]*?\n---\n/, '');
    const kresby = md.match(/<img[^>]*>/g) || [];
    const html = execFileSync('pandoc', ['-f', 'gfm', '-t', 'html'], { input: md.replace(/<img[^>]*>/g, '') }).toString();
    // nahoře scéna a nastavení vedle sebe, pod nimi oba plány světla, pak text ve dvou sloupcích
    const [hlava, ...oddily] = html.split(/(?=<h2)/);
    const nastaveni = oddily.shift();
    const tmp = path.join(koren, 'tisk', '.tmp.html');
    fs.writeFileSync(tmp, `<meta charset="utf-8"><style>${css}</style>${hlava}<div class="kresby">${kresby[0]}<div>${nastaveni}</div>`
      + `${kresby.slice(1).join('')}</div><div class="text">${oddily.join('')}</div>`);
    await p.goto('file://' + tmp);
    const pdf = await p.pdf({ preferCSSPageSize: true, printBackground: true });
    const stran = (pdf.toString('latin1').match(/\/Type\s*\/Page\b/g) || []).length;
    fs.writeFileSync(path.join(koren, 'tisk', f.replace('.md', '.pdf')), pdf);
    if (stran !== 1) { console.log(`${f}: ${stran} strany`); chyby++; }
    fs.unlinkSync(tmp);
  }
  await b.close();
  console.log(`${karty.length} PDF, přetékajících ${chyby}`);
  process.exit(chyby ? 1 : 0);
})();

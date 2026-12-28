'use strict';
const obsah = document.getElementById('obsah');
let karty = [], zaklady = [], temata = [], stazeno = 0, hledane = '', zprava = '';

const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const holy = s => s.normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();

async function nacti(cesta) {
  const r = await fetch('obsah/' + cesta, { cache: 'no-store' });
  if (!r.ok) throw new Error('chybí ' + cesta);
  return r.text();
}

function hlavicka(text) {
  const pole = {};
  const m = text.match(/^---\n([\s\S]*?)\n---\n/);
  for (const radek of m ? m[1].split('\n') : []) {
    const i = radek.indexOf(':');
    if (i > 0) pole[radek.slice(0, i)] = radek.slice(i + 1).trim().replace(/^"|"$/g, '');
  }
  return pole;
}

// Odkaz uvnitř příručky převede na adresu v aplikaci.
function cil(url) {
  if (/^https:\/\//.test(url)) return url;
  const m = url.match(/(karty|zaklady)\/([\w-]+)\.md/) || url.match(/^()([\w-]+)\.md/);
  if (!m) return null;
  const slozka = m[1] || (/^\d{3}-/.test(m[2]) ? 'karty' : 'zaklady');
  return '#' + slozka + '/' + m[2];
}

const radkove = s => esc(s)
  .replace(/`([^`]+)`/g, '<code>$1</code>')
  .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
  .replace(/\*([^*]+)\*/g, '<em>$1</em>')
  .replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (_, t, u) => cil(u) ? `<a href="${cil(u)}">${t}</a>` : t);

// Jen ta část Markdownu, kterou karty a základy používají.
function markdown(text) {
  const radky = text.replace(/^---\n[\s\S]*?\n---\n/, '').split('\n');
  let h = '', seznam = '', tabulka = false;
  const zavri = () => {
    if (seznam) h += `</${seznam}>`;
    if (tabulka) h += '</table>';
    seznam = ''; tabulka = false;
  };
  for (const radek of radky) {
    let m;
    if ((m = radek.match(/^\s*<img src="\.\.\/(kresby\/[\w-]+\.svg)" alt="([^"]*)"/))) {
      zavri(); h += `<img src="obsah/${m[1]}" alt="${esc(m[2])}">`;
    } else if ((m = radek.match(/^(#{1,3}) (.*)/))) {
      zavri(); h += `<h${m[1].length}>${radkove(m[2])}</h${m[1].length}>`;
    } else if (radek.startsWith('|')) {
      if (/^\|[\s:|-]+$/.test(radek)) continue;
      const bunky = radek.split('|').slice(1, -1).map(b => b.trim());
      if (!tabulka) { zavri(); h += '<table>'; tabulka = true; }
      h += '<tr>' + bunky.map(b => `<td>${radkove(b)}</td>`).join('') + '</tr>';
    } else if ((m = radek.match(/^(-|\d+\.) (.*)/))) {
      const typ = m[1] === '-' ? 'ul' : 'ol';
      if (seznam !== typ) { zavri(); h += `<${typ}>`; seznam = typ; }
      h += `<li>${radkove(m[2])}</li>`;
    } else if (radek.trim()) {
      zavri(); h += `<p>${radkove(radek)}</p>`;
    } else zavri();
  }
  zavri();
  return h;
}

async function nactiVse() {
  const s = JSON.parse(await nacti('seznam.json'));
  stazeno = s.stazeno;
  karty = await Promise.all(s.karty.filter(j => j.endsWith('.md')).map(async j => {
    const text = await nacti('karty/' + j);
    return { jmeno: j.slice(0, -3), ...hlavicka(text) };
  }));
  zaklady = await Promise.all(s.zaklady.filter(j => j.endsWith('.md')).map(async j => {
    const text = await nacti('zaklady/' + j);
    return { jmeno: j.slice(0, -3), nazev: (text.match(/^# (.*)/m) || [, j])[1] };
  }));
  temata = [];
  for (const radek of (await nacti('scripts/sceny.txt')).split('\n')) {
    if (radek.startsWith('# ')) temata.push({ nazev: radek.slice(2).trim(), cisla: [] });
    else if (radek.trim()) temata.at(-1).cisla.push(...radek.split(';').map(p => p.trim().slice(0, 3)));
  }
}

function vypisKarty() {
  const q = holy(hledane.trim());
  let h = '';
  for (const t of temata) {
    const moje = karty.filter(k => t.cisla.includes(k.cislo) &&
      (!q || holy(`${k.cislo} ${k.nazev} ${t.nazev}`).includes(q)));
    if (!moje.length) continue;
    h += `<h2>${esc(t.nazev)}</h2>` + moje.map(k =>
      `<a class="polozka" href="#karty/${k.jmeno}"><b>${esc(k.cislo)}</b><span>${esc(k.nazev)}</span></a>`).join('');
  }
  document.getElementById('karty').innerHTML = h || '<p>Nic nenalezeno.</p>';
}

function uvod() {
  const datum = stazeno ? 'staženo ' + new Date(stazeno).toLocaleDateString('cs') : 'z instalace';
  obsah.innerHTML = `<h1>Fotopříručka</h1>
    <input id="hledat" type="search" placeholder="Hledat scénu nebo číslo" value="${esc(hledane)}">
    <div id="karty"></div>
    <h2>Základy</h2>` +
    zaklady.map(z => `<a class="polozka" href="#zaklady/${z.jmeno}">${esc(z.nazev)}</a>`).join('') +
    `<h2>Obsah</h2><p class="drobne">Karet: ${karty.length}, ${datum}.</p>
    <button id="aktualizovat">Aktualizovat z GitHubu</button>
    <p class="drobne" id="zprava">${esc(zprava)}</p>`;
  document.getElementById('hledat').oninput = e => { hledane = e.target.value; vypisKarty(); };
  document.getElementById('aktualizovat').onclick = () => {
    if (!window.Aplikace) return;
    document.getElementById('zprava').textContent = 'Stahuji…';
    Aplikace.aktualizovat();
  };
  vypisKarty();
}

let polohaUvodu = 0, naUvodu = false;
async function zobraz() {
  if (naUvodu) polohaUvodu = scrollY;
  const m = location.hash.match(/^#(karty|zaklady)\/([\w-]+)$/);
  naUvodu = !m;
  if (!m) { uvod(); scrollTo(0, polohaUvodu); return; }
  try {
    obsah.innerHTML = '<a class="zpet" href="#">← Obsah</a>' + markdown(await nacti(`${m[1]}/${m[2]}.md`));
  } catch (e) {
    obsah.innerHTML = '<a class="zpet" href="#">← Obsah</a><p>Stránka tu není.</p>';
  }
  scrollTo(0, 0);
}

window.poAktualizaci = async (text, hotovo) => {
  zprava = text;
  if (hotovo) await nactiVse();
  if (naUvodu) { polohaUvodu = scrollY; uvod(); scrollTo(0, polohaUvodu); }
};

history.scrollRestoration = 'manual';
addEventListener('hashchange', zobraz);
nactiVse().then(zobraz).catch(e => { obsah.textContent = 'Obsah nejde načíst: ' + e.message; });

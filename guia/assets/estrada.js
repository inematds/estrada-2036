/* Estrada interativa do guia. Tudo acontece no navegador: nada é enviado nem guardado. */
(function () {
  var box = document.getElementById('estrada'); if (!box || !window.ESTRADA) return;
  var X = window.ESTRADA_T, D = window.ESTRADA, base = box.getAttribute('data-assets');
  var ANOS = [2027, 2028, 2029, 2030, 2031, 2032, 2033, 2034, 2035, 2036];
  function cena(a) { return a <= 2030 || a === 2036 ? String(a) : (a <= 2032 ? '2031-32' : '2033-35'); }
  function el(id) { return document.getElementById(id); }
  var reduz = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nasci = el('e-nasci'), nome2 = el('e-nome2'), nasci2 = el('e-nasci2'), erro = el('e-erro'),
      frase = el('e-frase'), lista = el('e-paradas'), trilho = el('e-trilho'), play = el('e-play'),
      copiar = el('e-copiar'), aviso = el('e-aviso'), fotos = [el('e-foto-a'), el('e-foto-b')];
  var atual = 2027, frente = 0, timer = null, HOJE = 2026;

  function no(tag, cls, txt) { var n = document.createElement(tag); if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; }
  function ler(campo) { var v = campo.value.trim(); if (!/^\d{4}$/.test(v)) return null; v = +v; return v >= 1916 && v <= HOJE ? v : null; }
  function fr(m, o) { return m.replace(/\{(\w+)\}/g, function (_, k) { return o[k]; }); }
  function anos(n) { return n === 0 ? X.menos1 : fr(n === 1 ? X.ano1 : X.anosN, { n: n }); }
  function quando(s) {
    var p = s.split('-'); if (p.length === 1) return s;
    var d = new Date(Date.UTC(+p[0], +p[1] - 1, p[2] ? +p[2] : 1));
    return new Intl.DateTimeFormat(X.lang, p[2] ? { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' } : { month: 'long', year: 'numeric', timeZone: 'UTC' }).format(d);
  }
  function intervalo(p) { return p.de === p.ate ? String(p.de) : p.de + '–' + p.ate; }

  ANOS.forEach(function (a) {
    var b = no('button', 'e-ano'); b.type = 'button'; b.setAttribute('data-ano', a);
    b.appendChild(no('b', '', a)); b.appendChild(no('span', '', '·'));
    b.addEventListener('click', function () { parar(); ir(a); }); trilho.appendChild(b);
  });
  ['2028', '2029', '2030', '2031-32', '2033-35', '2036'].forEach(function (c) { (new Image()).src = base + 'anos/' + c + '.jpg'; });

  function cartao(p) {
    var c = no('article', 'e-card t-' + p.cls);
    var h = no('p', 'e-linha'); h.appendChild(no('span', 'e-tipo', X.tipos[p.tipo]));
    h.appendChild(no('span', 'e-quem', fr(X.disse, { quem: p.quem, data: quando(p.dito_em) }))); c.appendChild(h);
    c.appendChild(no('h3', '', p.titulo));
    if (p.de !== p.ate) c.appendChild(no('p', 'e-faixa', fr(X.faixa, { f: intervalo(p) })));
    c.appendChild(no('p', '', p.afirmacao));
    var f = no('p', 'e-acao'); f.appendChild(no('b', '', X.agora + ' ')); f.appendChild(document.createTextNode(p.acao)); c.appendChild(f);
    var d = no('details'), s = no('summary', '', X.mais); d.appendChild(s);
    function linha(r, t) { var q = no('p'); q.appendChild(no('b', '', r + ' ')); q.appendChild(document.createTextNode(t)); d.appendChild(q); }
    linha(X.cuidado, p.cautela); linha(X.sinal, p.sinal);
    if (p.antes) linha(X.mudou, fr(X.mudouT, { antes: p.antes, agora: p.agora }));
    var a = no('a', '', X.fonte); a.href = p.fonte; a.target = '_blank'; a.rel = 'noopener'; var q = no('p'); q.appendChild(a); d.appendChild(q);
    c.appendChild(d); return c;
  }
  var CLS = { 'MEDIDO': 'medido', 'PREVISÃO': 'previsao', 'META': 'meta', 'PLANO': 'plano' };
  D.forEach(function (p) { p.cls = CLS[p.tipo]; });

  function fraseDo(a) {
    var n = ler(nasci), m = ler(nasci2), t = n === null ? fr(X.semIdade, { a: a }) : fr(X.voce, { a: a, i: anos(a - n) });
    if (n !== null && m !== null) t += ' ' + fr(X.outro, { nome: nome2.value.trim() || X.outroNome, i: anos(a - m) });
    return t;
  }
  function pintar() {
    var n = ler(nasci), v = nasci.value.trim(), v2 = nasci2.value.trim();
    erro.textContent = (v.length >= 4 && n === null) || (v2.length >= 4 && ler(nasci2) === null) ? X.invalido : '';
    frase.textContent = fraseDo(atual); frase.classList.toggle('tem', n !== null);
    [].forEach.call(trilho.children, function (b) {
      var a = +b.getAttribute('data-ano'); b.lastChild.textContent = n === null ? '?' : (a - n);
      b.setAttribute('aria-pressed', a === atual ? 'true' : 'false');
      b.setAttribute('aria-label', n === null ? String(a) : fr(X.voce, { a: a, i: anos(a - n) }));
    });
  }
  function ir(a) {
    var muda = a !== atual || !lista.firstChild, antes = cena(atual); atual = a;
    if (cena(a) !== antes) {
      var nova = fotos[1 - frente]; nova.src = base + 'anos/' + cena(a) + '.jpg'; nova.alt = fr(X.alt, { a: cena(a) });
      var troca = function () { if (cena(atual) !== cena(a)) return; nova.classList.add('on'); fotos[1 - fotos.indexOf(nova)].classList.remove('on'); frente = fotos.indexOf(nova); };
      if (nova.decode) nova.decode().then(troca, troca); else troca();
    }
    if (muda) {
      lista.textContent = '';
      var ps = D.filter(function (p) { return p.ano === a; });
      if (!ps.length) lista.appendChild(no('p', 'e-vazio', fr(X.vazio, { a: a })));
      ps.forEach(function (p) { lista.appendChild(cartao(p)); });
      var abertas = D.filter(function (p) { return p.ano !== a && p.de <= a && p.ate >= a; });
      if (abertas.length) { var t = no('p', 'e-vazio', X.aberta + ' ' + abertas.map(function (p) { return p.titulo + ' (' + intervalo(p) + ')'; }).join('; ') + '.'); lista.appendChild(t); }
    }
    pintar();
  }
  function parar() { if (timer) { clearInterval(timer); timer = null; play.textContent = X.andar; } }
  play.addEventListener('click', function () {
    if (timer) { parar(); return; }
    if (atual === 2036) ir(2027); play.textContent = X.parar;
    timer = setInterval(function () { if (atual >= 2036) { parar(); return; } ir(atual + 1); }, reduz ? 5000 : 3400);
  });
  [nasci, nasci2, nome2].forEach(function (c) { c.addEventListener('input', pintar); });
  el('e-form').addEventListener('submit', function (ev) {
    ev.preventDefault(); if (ler(nasci) === null) { erro.textContent = X.invalido; nasci.focus(); return; }
    nasci.blur(); pintar(); var r = box.querySelector('.e-tela').getBoundingClientRect();
    if (r.top > innerHeight * .5 || r.top < 0) box.querySelector('.e-tela').scrollIntoView({ behavior: reduz ? 'auto' : 'smooth', block: 'start' });
    parar(); ir(2027);
  });
  function texto() {
    var l = [X.copiaTit, ''];
    ANOS.forEach(function (a) {
      l.push(fraseDo(a)); D.filter(function (p) { return p.ano === a; }).forEach(function (p) {
        l.push('- [' + X.tipos[p.tipo] + '] ' + p.titulo + ' — ' + p.quem + '. ' + X.agora + ' ' + p.acao); }); l.push(''); });
    l.push(X.copiaFim); return l.join('\n');
  }
  copiar.addEventListener('click', function () {
    var a = document.createElement('textarea'); a.value = texto(); a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0';
    document.body.appendChild(a); a.select(); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} document.body.removeChild(a);
    function diz(b) { aviso.textContent = b ? X.copiada : X.copiaErro; setTimeout(function () { aviso.textContent = ''; }, 4000); }
    if (ok || !navigator.clipboard) diz(ok); else navigator.clipboard.writeText(texto()).then(function () { diz(true); }, function () { diz(false); });
  });
  var bp = el('copiarPlano'), ap = el('avisoPlano');
  bp.addEventListener('click', function () {
    var a = document.createElement('textarea'); a.value = el('planoTxt').textContent.trim(); a.setAttribute('readonly', ''); a.style.position = 'fixed'; a.style.opacity = '0';
    document.body.appendChild(a); a.select(); var ok = false; try { ok = document.execCommand('copy'); } catch (e) {} document.body.removeChild(a);
    function diz(b) { ap.textContent = b ? X.planoOk : X.copiaErro; }
    if (ok || !navigator.clipboard) diz(ok); else navigator.clipboard.writeText(el('planoTxt').textContent.trim()).then(function () { diz(true); }, function () { diz(false); });
  });
  box.classList.add('pronta'); ir(2027);
})();

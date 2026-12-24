/* Learning mode (Zev, 2026-12-24): a place of its own beside the Library, not a strip above a text.
   It opens on the text you are studying, at the sentence where you stopped; a sitting is the words that
   are due, a short recap, the next stretch of text, then a short quiz. Three pages: Today, My texts, Words.

   It shares the reader's own sentence cards (scripts, audio, tutor, notes), showing only the stretch
   being read. Everything is kept in RP.th, whose entries the service already merges by newest `t`:
     _L|<unit>          {on, t, id, p, k, q, c}         a text in the queue: the part and the next sentence; k: chosen here,
                                                        q: still waiting its turn, c: carried over from the older Learning mode
     _w|<language>|<key> {t, b, due, f, r, g, s, i}     a word: box, day due, form, reading, meaning, where met; x: removed
     _Lm                {on, t}                         older "texts you work on" have been carried over
   A unit is a whole work ("German|Kinder- und Hausmärchen"), or one text of a collection (key¦story id),
   or one named group of a work (key¦g:group). The place moves only when the reader taps Next here;
   nothing done in the Library moves it. The mode itself belongs to the device (localStorage lectMode). */
const LR_COLLECT = new Set(['Grimms\u2019 Fairy Tales', "Aesop's Fables", 'Tales of Times Past (Perrault)', 'Struwwelpeter', 'Afanasyev\u2019s Russian Fairy Tales']);
const LR_GROUPED = new Set(['The Poetic Edda', 'The Upanishads']);
const LR_STEPS = [1, 3, 7, 16, 35, 90];                       // days until a word comes back
const LR_LEVEL = ['New', 'Met before', 'Coming along', 'Coming along', 'Nearly yours', 'Known', 'Known'];
let LR = null;            // the stretch being read: {unit, mi, id, from, to, cur, again, plain, met}
let lrTab = 'today', lrBusy = 0, lrLibId = null;
const lrEsc = t => String(t == null ? '' : t).replace(/[&<>"']/g, c => '&#' + c.charCodeAt(0) + ';');
const lrShuf = a => { a = a.slice(); for (let i = a.length; i-- > 1;) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const lrS = (n, w) => fmtN(n) + ' ' + w + (n === 1 ? '' : 's');

/* ---------- texts ---------- */
function lrUnitOf(m){
  const k = workKeyOf(m), lab = m.workEn || m.work || '';
  if (LR_COLLECT.has(lab)) return k + '\u00a6' + m.id;
  if (LR_GROUPED.has(lab) && m.group) return k + '\u00a6g:' + m.group;
  return k;
}
function lrUnit(u){
  const [wk, sub] = u.split('\u00a6'), w = workOfKey(wk); if (!w) return null;
  let ix = w.indices, label = w.label, orig = '';
  if (sub && sub.startsWith('g:')) { ix = ix.filter(i => MANIFEST[i].group === sub.slice(2)); label = sub.slice(2); }
  else if (sub) { ix = ix.filter(i => MANIFEST[i].id === sub); if (ix.length) { label = (!LR_COLLECT.has(w.label) && MANIFEST[ix[0]].part) || MANIFEST[ix[0]].titleEn || MANIFEST[ix[0]].part || MANIFEST[ix[0]].title; orig = MANIFEST[ix[0]].title; } }
  if (!ix.length) return null;
  const m0 = MANIFEST[ix[0]];
  return { u, wk, w, ix, label, whole: !sub, lang: m0.language || '', orig: orig || (sub ? m0.title : m0.work || m0.title) || label, from: sub ? w.label + ', ' : '' };
}
const lrLen = id => (SIZES[id] || [0])[0];
/* The record with its place put right: past the end of a part means the start of the next. */
function lrPlace(u){
  const U = lrUnit(u), r = RP.th['_L|' + u]; if (!U || !r) return null;
  let k = U.ix.findIndex(i => MANIFEST[i].id === r.id), p = r.p | 0; if (k < 0) { k = 0; p = 0; }
  while (lrLen(MANIFEST[U.ix[k]].id) && p >= lrLen(MANIFEST[U.ix[k]].id) && k + 1 < U.ix.length) { k++; p = 0; }
  const mi = U.ix[k], m = MANIFEST[mi], n = lrLen(m.id);
  let tot = 0, done = 0; U.ix.forEach((i, j) => { const z = lrLen(MANIFEST[i].id); tot += z; if (j < k) done += z; });
  return { U, r, k, mi, m, p, n, tot, done: done + Math.min(p, n || p), fin: !!n && p >= n && k === U.ix.length - 1 };
}
function lrPut(u, id, p, wait){ RP.th['_L|' + u] = Object.assign({ on: 1, t: Date.now(), id, p, k: 1 }, wait ? { q: 1 } : null); rpSave(); }
function lrMine(){ return Object.keys(RP.th).filter(k => k.startsWith('_L|') && RP.th[k].on && lrUnit(k.slice(3))).map(k => k.slice(3)).sort((a, b) => RP.th['_L|' + b].t - RP.th['_L|' + a].t); }
/* Brought over from the older Learning mode, whose place was only the last page opened in the Library.
   It never opens by itself; a whole work ("loose") is also asked about again: from where? */
function lrCarried(u){ const x = RP.th['_L|' + u], c = RP.th._Lm; return !!x && !x.k && (!!x.c || (!!c && x.t <= c.t)); }
function lrLoose(u){ if (!lrCarried(u)) return false; const U = lrUnit(u); return !!U && U.ix.length > 1; }
/* The text Learning opens on: one the reader has chosen, before any still waiting in the queue. */
function lrNow(){
  const all = lrMine(), a = all.filter(u => !lrCarried(u)), wait = u => RP.th['_L|' + u].q, go = u => !lrPlace(u).fin;
  return a.find(u => !wait(u) && go(u)) || a.find(go) || (all.length === 1 && !lrLoose(all[0]) ? all[0] : all.length > a.length ? null : a[0]) || null;
}
function lrOpen(u){ if (!lrLoose(u)) return lrSit(u, false); const x = RP.th['_L|' + u]; lrOffer = { u, id: x.id, p: x.p | 0, step: 'where', back: 'texts' }; lrGo('offer'); }
const lrHas = u => !!(RP.th['_L|' + u] && RP.th['_L|' + u].on);
/* One part of a longer work can be studied by itself: its unit is the work and the part's id. */
const lrPartUnit = m => workKeyOf(m) + '\u00a6' + m.id;
function lrHeld(m){ const a = lrUnitOf(m), b = lrPartUnit(m); return lrHas(b) && !lrLoose(b) ? b : lrHas(a) && !lrLoose(a) ? a : null; }
function lrPartName(P){ return P.U.ix.length > 1 ? (P.m.part || P.m.titleEn || P.m.title) : ''; }
const lrV = t => /[\u1820-\u18aa]/.test(t || '') ? ' lrVert' : '';   // Mongol script runs top to bottom
const lrCap = t => t.charAt(0).toUpperCase() + t.slice(1);
function lrAt(P){ return 'sentence ' + (P.p + 1) + (P.n ? ' of ' + P.n : ''); }
/* Texts opened in the Library with a place, not yet among the reader's own. */
function lrRecent(){
  const seen = new Set(), out = [];
  Object.keys(RP.s).filter(id => (RP.s[id].t || 0) && ((RP.s[id].n || 0) > 1 || (RP.s[id].p || 0) > 1)).sort((a, b) => RP.s[b].t - RP.s[a].t).forEach(id => {
    const m = manifestOf(id); if (!m) return; const u = lrUnitOf(m);
    if (seen.has(u) || lrHeld(m) || (lrLen(id) && (RP.s[id].p || 0) >= lrLen(id) - 1 && !lrUnit(u).whole)) return;
    seen.add(u); out.push({ u, id, p: rpPosOf(id) });
  });
  return out.slice(0, 6);
}
/* Once: the texts chosen in the earlier Learning mode, each at the place the Library remembers. In a
   collection the whole collection had been "the text"; now each tale begun there is its own. */
function lrCarry(){
  if (RP.th._Lm) return;
  myTexts().forEach(wk => {
    const w = workOfKey(wk), ids = w.indices.map(i => MANIFEST[i].id).filter(id => RP.s[id] && RP.s[id].t).sort((a, b) => RP.s[b].t - RP.s[a].t);
    const one = LR_COLLECT.has(w.label) || LR_GROUPED.has(w.label);
    (one ? ids.filter(id => (RP.s[id].n || 0) > 1 || rpPosOf(id) > 1).slice(0, 5) : [ids[0] || MANIFEST[w.indices[0]].id]).forEach(id => {
      const u = lrUnitOf(manifestOf(id)); if (!RP.th['_L|' + u]) RP.th['_L|' + u] = { on: 1, t: (RP.s[id] || {}).t || Date.now(), id, p: rpPosOf(id), c: 1 };
    });
  });
  RP.th._Lm = { on: 1, t: Date.now() }; rpSave();
}
/* A sentence read here counts toward the work's total and its goal, but leaves the Library's place alone. */
function lrMark(s, i){
  const st = rpEntry(s.id); if (bmHas(st.r || '', i)) return;
  const un = sentUnitsAll(s.sentences, s.numbering)[i] || 1, m = manifestOf(s.id); if (!m) return;
  st.r = bmSet(st.r || '', i); st.n = (st.n || 0) + 1; st.u = (st.u || 0) + un;
  if (!st.f && lrLen(s.id) && st.n >= lrLen(s.id) * 0.95) st.f = dayKey();
  const wk = workKeyOf(m), ws = workStats(wk), d = RP.d[dayKey()] || (RP.d[dayKey()] = {});
  d[wk] = (d[wk] || 0) + (ws && ws.lines ? un : 1);
}

/* ---------- words ---------- */
/* The plain meaning at the head of a glossary entry, short enough for a list or a quiz; '' if none is fit. */
/* Notes about grammar, spelling or a sign, which say nothing about what the word means. */
const LR_GRAM = /\b(dative|genitive|accusative|nominative|locative|ablative|vocative|instrumental|infinitive|participle|singular|plural|ending|suffix(es)?|prefix|determinative|particle|enclitic|clitic|quotative|reflexive|causative|imperative|marker|preverb|copula|pronoun|verbal|sumerogram|misprint|printed|abbreviation|unread|untranslat\w*|not translated|not identified|compound of|short for|set phrase|(a|the) verb|the (subject|object)|direct object|epic form|(the|a) \S+ signs?|marks (a|the|that|an|where)|(opens|closes|introduces|marking|introducing) an? |triad of)(?=\W|$)|^(also|here|see|past|pres|nom|acc|gen|dat|conj|prep|fem|masc|\dr?[snt][td]h? person)\b|^(a|an|the)( [\w’'-]+)* (sur)?name( in pastoral)?$|^(unknown word|proper name|personal name|place name)\b/i;
const lrBare = t => String(t || '').normalize('NFD').replace(/[^\p{L}]/gu, '').toLowerCase();
/* A few words of plain English from a glossary entry, or '' when it holds none. `own`: the word's spellings. */
function lrShort(raw, form, lang, own){
  const d0 = String(raw || '').split(' \u00b7 ')[0].replace(/\([^()]*\)/g, ' ').replace(/\[[^\]]*\]/g, ' ').replace(/[([].*$/, '').replace(/\s[Aa]lso\s.*$/, '');
  const segs = d0.split(/ \u2014 /), names = own ? own.map(lrBare) : []; let name = '';
  for (let i = own || segs.length < 2 ? 0 : 1; i < Math.min(segs.length, 3); i++) {
    let seg = segs[i]; const q = /[\u0370-\uffff]/.test(seg.replace(/[‐-⁯]/g, '')) && seg.match(/[‘']([^’']{2,48})[’']/); if (q) seg = q[1];   // Korean entries quote the English
    let d = seg.replace(/^[\s=“‘'"]+/, '').split(/[;:.=“”"|«»]/)[0].replace(/\s+/g, ' ').replace(/\s+,/g, ',').replace(/^[\s,’']+|[\s,’'+]+$/g, '');
    if (/^(Arabic|Hebrew)$/.test(lang || '') && d.includes(',')) d = d.split(',').slice(1).join(',').trim();
    d = d.replace(/ \+ -.*$/, '').replace(/([,\s])['‘][^'’]*$/, '').replace(/['’](?=,)/g, (q, at, t) => /['‘]\w/.test(t.slice(0, at)) ? q : '').replace(/, i$/, '').replace(/[\s,\u2014\u2013]+$/, '');
    if (!/[a-z]{2}/i.test(d) || d.length > 48 || /[…?]/.test(d) || /^-|-$/.test(d) || LR_GRAM.test(d)) continue;
    if (own && !i && names.includes(lrBare(d))) name = d;
    if (own && segs.length > 1 && !i && (names.includes(lrBare(d)) || /[^\x00-\u00ff’‘–]/.test(d))) continue;
    if (form && d.toLowerCase() === String(form).toLowerCase()) continue;
    return d;
  }
  return name;
}
const LR_SMALL = new Set('the a an and or but of to in on at by for from with as is am are was were be been it its he she they them his her him their this that these those who which what not no so if then there here my your our me you i we us one do did has have had will shall would than when where all very also up down out into upon about'.split(' '));
const lrFit = g => !!g && g.toLowerCase().split(/[^a-z']+/).some(x => x.length > 1 && !LR_SMALL.has(x));
const lrGlyphs = w => (w.glyphs || []).filter(g => !/^(punct?|div)/.test(g.role || '') && g.sign !== 'DIV' && g.sign !== 'DIVIDER').map(g => g.s || '').join('').replace(/[\s\u0F0B।]+$/, '');
const lrOneWord = /Chinese/;   // there the first entry is the whole word and the rest are its characters
function lrItemW(s, w, i){   // a word of a glyph-by-glyph text
  const f = lrGlyphs(w), mo = w.morph || [], one = lrOneWord.test(s.language || '') ? mo.slice(0, 1) : mo,
    g0 = one.map(x => ({ l: x.lemma, g: lrShort(x.gloss, '', '', [x.lemma, w.say, w.reading]) }));
  let r = w.say || w.reading || ''; if (f && r.startsWith(f)) r = r.slice(f.length).trim();
  const full = (w.morph || []).map(x => x.gloss).filter(Boolean).join(' + ');
  let g = g0.map(x => x.g).filter(Boolean).slice(0, 3).join(' + '); if (g.length > 48) g = (g0.find(x => x.g) || {}).g || '';
  return { key: ((w.morph && w.morph[0] && w.morph[0].lemma) || w.reading || f) + '', f: f || r, r: f && f !== r ? r : '', g, full, i, num: w.num !== undefined };
}
function lrItemT(s, tok, i){
  const key = wordKey(tok), gl = s.glossary || {}, raw = s === story ? glossFor(key) : gl[key];
  return { key, f: tok, r: '', g: lrShort(raw, tok, s.language), full: raw || '', i };
}
function lrItems(s, i){ const x = s.sentences[i]; return x.words ? x.words.map(w => lrItemW(s, w, i)) : (x.t.match(WORD_RE) || []).map(t => lrItemT(s, t, i)); }
/* Words of a story worth asking about: a clear meaning, not a small function word, not everywhere in it. */
function lrGood(s){
  if (s._lrGood && s._lrGloss === !!s.glossary) return s._lrGood;
  const n = {}, by = {};
  s.sentences.forEach((x, i) => lrItems(s, i).forEach(w => { n[w.key] = (n[w.key] || 0) + 1; if (!by[w.key]) by[w.key] = w; }));
  const cap = Math.max(4, s.sentences.length / 6);
  s._lrGloss = !!s.glossary;
  return (s._lrGood = Object.values(by).filter(w => lrFit(w.g) && lrBare(w.g) !== lrBare(w.r || w.f) && !w.num && n[w.key] <= cap && !/[\[\]…▢⬚]/.test(w.f) && w.f));
}
const lrWk = (lang, key) => '_w|' + lang + '|' + key;
function lrWords(lang){ return Object.keys(RP.th).filter(k => k.startsWith('_w|') && !RP.th[k].x && (!lang || k.split('|')[1] === lang)); }
const lrDue = lang => { const d = dayKey(); return lrWords(lang).filter(k => RP.th[k].due <= d).sort((a, b) => RP.th[a].due < RP.th[b].due ? -1 : 1); };
function lrKeep(lang, sid, w){
  const k = lrWk(lang, w.key), o = RP.th[k], again = o && !o.x;
  RP.th[k] = { t: Date.now(), b: again ? Math.min(o.b, 2) : 0, due: again && o.due < dayAdd(dayKey(), 1) ? o.due : dayAdd(dayKey(), 1), f: w.f.slice(0, 60), r: (w.r || '').slice(0, 60), g: (w.g || w.full || '').slice(0, 80), s: sid, i: w.i };
  rpSave(); return !again;
}
function lrScore(k, ok){
  const o = RP.th[k]; if (!o || o.x) return;
  const b = ok ? Math.min(6, o.b + 1) : 0;
  RP.th[k] = Object.assign({}, o, { t: Date.now(), b, due: dayAdd(dayKey(), ok ? LR_STEPS[b - 1] : 1) }); rpSave();
}
/* Called by the word popups. Only words looked up while reading here are kept. */
function lrTap(kind, w, i){
  const nt = $('popLr'); if (nt) nt.textContent = '';
  if (!LR || !story || i < 0) return;
  const it = kind === 'w' ? lrItemW(story, w, i) : lrItemT(story, w, i);
  if (!it.f || it.num || !(it.g || it.full)) return;
  const fresh = lrKeep(story.language || '', story.id, it); LR.met.set(it.key, it);
  if (nt) nt.textContent = fresh ? 'Added to your words. It will come back in review.' : 'In your words.';
}

/* ---------- the stretch of text for one sitting ---------- */
const lrEn = x => x.i || x.l || '';
/* About a page: 700 letters of English or 8 sentences; a text with named scenes keeps to them. */
function lrCuts(s, rec){
  const N = s._full || s.sentences.length, cuts = [0];
  if (rec && rec.length && rec.every(g => g.name)) { rec.forEach(g => { if (g.upTo < N) cuts.push(g.upTo); }); }
  else {
    let n = 0, c = 0;
    s.sentences.forEach((x, i) => { n++; c += lrEn(x).length; if (i + 1 < N && ((c >= 700 && n >= 3) || n >= 8 || c >= 1600)) { cuts.push(i + 1); n = c = 0; } });
    if (cuts.length > 1 && N - cuts[cuts.length - 1] < 3) cuts.pop();
  }
  cuts.push(N); return cuts;
}
const LR_REC = {};
async function lrRecaps(m){
  await recapIdxP; const f = RECAP_IDX && RECAP_IDX[m.workEn || m.work || m.titleEn || m.title]; if (!f) return null;
  if (LR_REC[f] === undefined) LR_REC[f] = await fetch(f, { cache: 'no-cache' }).then(r => r.ok ? r.json() : null).catch(() => null);
  return LR_REC[f] && LR_REC[f].parts || null;
}
/* What happened before the reader's place: the written recap where a text has one, else the English of
   the last lines read. Never anything from further on. */
function lrBefore(P, s, rec){
  if (rec) {
    const segs = []; P.U.ix.slice(0, P.k + 1).forEach((i, j) => (rec[MANIFEST[i].id] || []).forEach(g => { if (j < P.k || g.upTo <= P.p) segs.push(g); }));
    if (segs.length) return { h: 'The story so far', t: segs.slice(-1)[0].text };
  }
  if (P.p > 0) return { h: 'Just before this', t: s.sentences.slice(Math.max(0, P.p - 2), P.p).map(lrEn).join(' ').replace(/\s*\n\s*/g, ' ') };
  if (P.k > 0) return { h: 'Just before this', t: 'You finished \u201c' + (MANIFEST[P.U.ix[P.k - 1]].part || MANIFEST[P.U.ix[P.k - 1]].titleEn) + '\u201d.' };
  return null;
}

/* ---------- pages ---------- */
const lrBox = () => $('lr');
function lrDir(s){ return s && s.rtl ? ' dir="rtl"' : ''; }
function lrOrig(s, x, mark){   // an original sentence with its reading line
  let h = lrEsc(x.t.trim()); if (mark) { const at = x.t.trim().indexOf(mark); if (at >= 0) h = lrEsc(x.t.trim().slice(0, at)) + '<mark>' + lrEsc(mark) + '</mark>' + lrEsc(x.t.trim().slice(at + mark.length)); }
  const tr = x.tr || (x.words ? x.words.map(w => lrItemW(s, w, 0).r).filter(Boolean).join(' ') : '');
  return '<p class="lrO' + lrV(x.t) + '"' + lrDir(s) + '>' + h + '</p>' + (tr && tr !== x.t ? '<p class="lrTr">' + lrEsc(tr) + '</p>' : '');
}
function lrShell(inner){
  document.body.classList.add('lrOn'); document.body.classList.remove('lrRead');
  lrBox().innerHTML = '<header class="lrHd"><div class="lrW"><b>Lectorium</b><nav>' + [['today', 'Today'], ['texts', 'My texts'], ['words', 'Words']].map(([k, n]) =>
    '<button type="button" data-lt="' + k + '"' + (lrTab === k ? ' aria-current="page"' : '') + '>' + n + '</button>').join('') + '</nav><button type="button" class="lrDoor">Library</button></div></header><div class="lrMain">' + inner +
    '</div><footer class="lrFt"><div class="lrW"><span>' + (inviteCode() ? 'Your place, texts and words are saved to your account.' : 'Your place, texts and words are saved in this browser. Sign in from Home to have them on every device.') + '</span><button type="button" class="lrLk" data-home>Home and account</button></div></footer>';
  lrBox().querySelectorAll('[data-lt]').forEach(b => b.onclick = () => lrGo(b.dataset.lt));
  lrBox().querySelector('.lrDoor').onclick = () => setMode2(false);
  lrBox().querySelector('[data-home]').onclick = openWelcome;
}
function lrStep(title, done, of, inner){   // one step of a sitting, without the tabs
  document.body.classList.add('lrOn'); document.body.classList.remove('lrRead');
  lrBox().innerHTML = '<div class="lrTop"><div class="lrW lrN"><button type="button" class="lrB" data-stop>Stop here</button>' + lrSegs(done, of) + '</div></div><div class="lrW lrN lrStack lrPad"><p class="lrMut">' + title + '</p>' + inner + '</div>';
  lrBox().querySelector('[data-stop]').onclick = lrStop; window.scrollTo(0, 0);
}
const lrSegs = (d, n) => '<div class="lrSegs" role="img" aria-label="' + d + ' of ' + n + ' done">' + Array.from({ length: Math.min(n, 24) }, (_, i) => '<i' + (i < d ? ' class="d"' : '') + '></i>').join('') + '</div>';
function lrGo(tab){ lrTab = tab; LR = null; lrRender(); window.scrollTo(0, 0); }
function lrRender(){ if (!learning() || LR || !MANIFEST.length) return; lrBusy++; try { hidePop(); stopSpeech(); } catch(e) {} ({ today: lrToday, texts: lrTexts, words: lrWordsPage, add: lrAdd, offer: lrOfferPage })[lrTab](); }
/* Leaving a sitting: through the browser's own Back, so the phone's Back button does the same. */
function lrStop(){ if (history.state && history.state.lr) history.back(); else lrGo('today'); }
function lrPush(){ if (!(history.state && history.state.lr)) try { history.pushState({ lr: 1 }, ''); } catch(e) {} }
window.addEventListener('popstate', e => { if (learning() && !(e.state && e.state.lr) && (LR || lrBox().querySelector('.lrTop'))) { try { rdHalt(); stopSpeech(); } catch(x) {} lrGo('today'); setTimeout(() => window.scrollTo(0, 0), 60); } });

async function lrToday(){
  const u = lrNow(), tick = lrBusy;
  if (!u) { if (lrMine().length) { lrTab = 'texts'; return lrTexts(); } lrTab = 'add'; lrAdd(true); return; }
  const P = lrPlace(u), U = P.U, others = lrMine().filter(x => x !== u).slice(0, 4), nd = lrDue(U.lang).length;
  const og = String(U.orig), cls = og.length > 26 ? ' s' : og.length > 14 ? ' m' : '';
  const said = lrSaid; lrSaid = '';
  lrShell('<section class="lrHero"><div class="lrW"><div class="lrTxt">' + (said ? '<p role="status"><b>' + said + '</b></p>' : '') + '<p>' + lrEsc(U.from + U.lang) + '</p><h1>' + lrEsc(U.label) + '</h1>' +
    (P.fin ? '<p class="lrBig">You have read all of it. Its words stay in review.</p>' :
      '<p class="lrBig">' + (P.done && lrFresh !== u ? 'You stopped at <b>' : 'Beginning at <b>') + (lrPartName(P) ? lrEsc(lrPartName(P)) + ', ' : '') + lrAt(P) + '</b>. Next line:</p><div class="lrNextLine">\u2026</div>') +
    '<div class="lrBar"><i style="width:' + (P.tot ? 100 * P.done / P.tot : 0) + '%"></i></div>' +
    '<div class="lrRow"><button type="button" class="lrGold" data-go>' + (P.fin ? (nd ? 'Review your words' : 'Choose another text') : P.done && lrFresh !== u ? 'Continue' : 'Begin') + '</button>' + (P.fin ? '' : '<button type="button" class="lrLk" data-just>Just read, no review</button>') + '</div></div>' +
    '<p class="lrArt' + cls + '" aria-hidden="true" dir="auto">' + lrEsc(og) + '</p></div></section>' +
    '<div class="lrW lrTwo lrPad"><section><h2>This sitting</h2><ol class="lrPlan"><li><span>Words that are due</span><span>' + (nd ? lrS(Math.min(nd, 8), 'word') : 'none today') + '</span></li>' +
    (P.fin ? '' : '<li><span>Read on</span><span data-len></span></li><li><span>A short quiz on what you read</span><span data-qz></span></li>') + '</ol>' + (U.whole && goalState(U.wk) ? '<p>' + lrEsc(goalState(U.wk).text) + '</p>' : '') + '<p class="lrMut">Stop whenever you like. Your place is kept to the sentence.</p></section>' +
    '<section class="lrStack"><div data-before></div>' + '<button type="button" class="lrLk" data-map>See the whole text and your place in it</button></section></div>' +
    (others.length ? '<div class="lrW lrPad0"><h2>Also in your queue</h2>' + others.map(x => { const Q = lrPlace(x); return '<div class="lrItem lrRow"><span><b>' + lrEsc(Q.U.label) + '</b><br><span class="lrMut">' + (Q.fin ? 'Finished' : lrLoose(x) ? 'Not started here yet' : lrEsc(lrCap((lrPartName(Q) ? lrPartName(Q) + ', ' : '') + lrAt(Q)))) + '</span></span><button type="button" class="lrB" data-sw="' + lrEsc(x) + '">' + (Q.fin ? 'Open' : lrLoose(x) || !Q.done ? 'Begin' : 'Continue') + '</button></div>'; }).join('') + '</div>' : ''));
  const q = s => lrBox().querySelector(s);
  q('[data-go]').onclick = () => P.fin ? (nd ? lrReview(lrDue(U.lang).slice(0, 8), () => lrStop()) : lrGo('add')) : lrSit(u, false);
  if (q('[data-just]')) q('[data-just]').onclick = () => lrSit(u, true);
  q('[data-map]').onclick = () => { lrOpenUnit = u; lrGo('texts'); };
  lrBox().querySelectorAll('[data-sw]').forEach(b => b.onclick = () => { const Q = lrPlace(b.dataset.sw); if (Q.fin) { lrOpenUnit = b.dataset.sw; lrGo('texts'); } else lrOpen(b.dataset.sw); });
  if (P.fin) return;
  try {
    const [s, rec] = await Promise.all([lrStory(P.mi), lrRecaps(P.m)]);
    if (tick !== lrBusy || !learning() || LR) return;
    const x = s.sentences[P.p], nl = q('.lrNextLine');
    if (!x) { nl.textContent = s._full ? 'The rest of this text opens with full access.' : ''; return; }
    let t = x.t.trim().replace(/\n/g, ' '); if (Array.from(t).length > 90) t = Array.from(t).slice(0, 90).join('').replace(/\s\S*$/, '') + ' \u2026';
    nl.innerHTML = '<p class="lrO' + lrV(t) + '"' + lrDir(s) + '>' + lrEsc(t) + '</p>';
    const to = lrCuts(s, rec && rec[P.m.id]).find(c => c > P.p); q('[data-len]').textContent = lrS(to - P.p, 'sentence'); q('[data-qz]').textContent = 'a few questions';
    const b = lrBefore(P, s, rec); if (b) q('[data-before]').innerHTML = '<h2>' + b.h + '</h2><p class="lrQ">' + lrEsc(b.t.length > 420 ? b.t.slice(0, 420).replace(/\s\S*$/, '') + ' \u2026' : b.t) + '</p>';
  } catch(e) { if (tick === lrBusy && q('.lrNextLine')) q('.lrNextLine').textContent = 'This text could not be loaded just now. Check your connection.'; }
}
/* The story for a manifest entry, cut to its opening where the reader's access is, as in the Library. */
async function lrStory(mi){
  const m = MANIFEST[mi]; if (gated()) await offerReady();
  let s = await getStory(m);
  if (gated() && openingOnly(m) && s.sentences.length > PREVIEW_N) s = Object.assign({}, s, { sentences: s.sentences.slice(0, PREVIEW_N), _full: s.sentences.length, _lrGood: null });
  return s;
}
let lrOpenUnit = null;
function lrTexts(){
  const mine = lrMine(); if (!mine.length) { lrTab = 'add'; return lrAdd(true); }
  const open = lrOpenUnit && mine.includes(lrOpenUnit) ? lrOpenUnit : mine.length === 1 ? mine[0] : null;
  lrShell('<div class="lrW lrStack lrPad"><div class="lrRow lrSp"><h1>' + (lrNow() ? 'My texts' : 'Which text do you want to study?') + '</h1><button type="button" class="lrB lrGoB" data-add>Add a text</button></div><p class="lrMut">This is your reading queue. The text you studied last opens first.</p>' + mine.map(u => {
    const P = lrPlace(u), U = P.U, g = U.whole && goalState(U.wk), long = U.whole && P.tot >= 200;
    return '<div class="lrItem lrStack"><div class="lrRow lrSp"><h2>' + lrEsc(U.label) + '</h2>' + (P.fin ? '<span class="lrChip">Finished</span>' : '<button type="button" class="lrB lrGoB" data-c="' + lrEsc(u) + '">' + (P.done && !lrLoose(u) ? 'Continue' : 'Begin') + '</button>') + '</div>' +
      '<p class="lrMut">' + lrEsc(U.from + U.lang) + '. ' + (P.fin ? 'All read.' : lrLoose(u) ? 'Not started here yet.' : lrEsc(lrCap((lrPartName(P) ? lrPartName(P) + ', ' : '') + lrAt(P))) + '.') + (U.ix.length > 1 && !lrLoose(u) ? ' ' + fmtN(P.done) + ' of ' + fmtN(P.tot) + ' sentences.' : '') + '</p>' +
      '<div class="lrBar"><i style="width:' + (P.tot && !lrLoose(u) ? 100 * P.done / P.tot : 0) + '%"></i></div>' + (g ? '<p>' + lrEsc(g.text) + '</p>' : '') +
      '<div class="lrRow"><button type="button" class="lrLk" data-o="' + lrEsc(u) + '" aria-expanded="' + (open === u) + '">' + (open === u ? 'Hide the parts' : 'See the parts') + '</button>' + (long ? '<button type="button" class="lrLk" data-g="' + lrEsc(U.wk) + '">' + (g ? 'Change the goal' : 'Set a goal') + '</button>' : '') + '<button type="button" class="lrLk" data-rm="' + lrEsc(u) + '">Take off this list</button></div>' +
      (open === u ? '<div data-map="' + lrEsc(u) + '">\u2026</div>' : '') + '</div>';
  }).join('') + '</div>');
  const all = (s, f) => lrBox().querySelectorAll(s).forEach(b => b.onclick = () => f(b));
  all('[data-add]', () => lrGo('add')); all('[data-c]', b => lrOpen(b.dataset.c));
  all('[data-o]', b => { lrOpenUnit = open === b.dataset.o ? 'none' : b.dataset.o; lrBusy++; lrTexts(); });
  all('[data-g]', b => openGoals(b.dataset.g));
  all('[data-rm]', b => { if (!b.dataset.sure) { b.dataset.sure = 1; b.textContent = 'Take it off? Tap again'; return; } const k = '_L|' + b.dataset.rm; RP.th[k] = Object.assign({}, RP.th[k], { on: 0, t: Date.now() }); rpSave(); lrGo('texts'); });
  if (open) lrMap(open, false);
}
async function lrMap(u, whole){
  const P = lrPlace(u), box = lrBox().querySelector('[data-map]'), tick = lrBusy; if (!box) return;
  let rows, cut = false;
  if (P.U.ix.length > 1) {
    rows = P.U.ix.map((mi, k) => ({ n: MANIFEST[mi].part || MANIFEST[mi].titleEn || MANIFEST[mi].title, mi, a: 0, b: lrLen(MANIFEST[mi].id), st: P.fin || k < P.k ? 'read' : k === P.k ? 'here' : 'off' }));
    if (!whole && rows.length > 14) { cut = true; rows = rows.slice(Math.max(0, P.k - 5), P.k + 7); }
  } else {
    let s, rec; try { [s, rec] = await Promise.all([lrStory(P.mi), lrRecaps(P.m)]); } catch(e) { box.textContent = 'Could not load the text just now.'; return; }
    if (tick !== lrBusy || !box.isConnected) return;
    const R = rec && rec[P.m.id], c = lrCuts(s, R);
    rows = c.slice(0, -1).map((a, k) => ({ n: R && R[k] && R[k].name || 'Sentences ' + (a + 1) + ' to ' + c[k + 1], mi: P.mi, a, b: c[k + 1], st: P.fin || c[k + 1] <= P.p ? 'read' : a <= P.p ? 'here' : 'off' }));
  }
  box.innerHTML = '<div class="lrMap">' + rows.map((r, k) => '<button type="button" data-k="' + k + '" class="' + r.st + '"><b>' + lrEsc(r.n) + '</b>' + (r.st === 'here' ? 'You are here, ' + lrAt(P) : r.st === 'read' ? 'Read' : 'Ahead of you') + '</button>').join('') + '</div>' + (cut ? '<button type="button" class="lrLk" data-all>Show all ' + fmtN(P.U.ix.length) + ' parts</button>' : '') + '<div data-act></div>';
  if (cut) box.querySelector('[data-all]').onclick = () => lrMap(u, true);
  box.querySelectorAll('[data-k]').forEach(b => b.onclick = () => {
    const r = rows[+b.dataset.k]; if (r.st === 'here') return lrSit(u, true);
    box.querySelector('.lrAct') && box.querySelector('.lrAct').remove();
    const d = document.createElement('div'); d.className = 'lrAct lrNote lrRow'; d.innerHTML = '<span>' + lrEsc(r.n) + '</span><button type="button" class="lrB" data-ag>' + (r.st === 'read' ? 'Read it again' : 'Look at it') + '</button><button type="button" class="lrB" data-mv>Move my place here</button>';
    b.after(d);
    d.querySelector('[data-ag]').onclick = () => lrRead({ unit: u, mi: r.mi, from: r.a, to: r.b, again: true });
    d.querySelector('[data-mv]').onclick = () => { lrPut(u, MANIFEST[r.mi].id, r.a); lrGo('today'); };
  });
}
function lrAdd(first){
  const rec = lrRecent();
  lrShell('<div class="lrW lrStack lrPad"><h1>' + (first === true ? 'What would you like to study?' : 'Add a text') + '</h1>' +
    (rec.length ? '<h2>Begun in the Library</h2><div>' + rec.map((x, k) => { const U = lrUnit(x.u); return '<div class="lrItem lrRow lrSp"><span><b>' + lrEsc(U.label) + '</b><br><span class="lrMut">' + lrEsc(U.from + U.lang) + '</span></span><button type="button" class="lrB lrGoB" data-r="' + k + '">Study this</button></div>'; }).join('') + '</div><h2>Everything in the Library</h2>' : '') +
    '<label class="lrMut" for="lrFind">Find a work, a tale or a language</label><input id="lrFind" type="search" placeholder="Iliad, Rapunzel, Hebrew" autocomplete="off"><div id="lrList"></div></div>');
  lrBox().querySelectorAll('[data-r]').forEach(b => b.onclick = () => { const x = rec[+b.dataset.r]; lrOffer = { u: x.u, id: x.id, p: x.p, step: 'where', back: 'add' }; lrGo('offer'); });
  const U = []; WORKS.forEach(w => { if (LR_COLLECT.has(w.label) || LR_GROUPED.has(w.label)) { const seen = new Set(); w.indices.forEach(i => { const u = lrUnitOf(MANIFEST[i]); if (!seen.has(u)) { seen.add(u); U.push({ u, wk: w, sub: true }); } }); } else U.push({ u: w.key, wk: w }); });
  U.forEach(x => { x.o = lrUnit(x.u); x.h = (x.o.label + ' ' + x.o.orig + ' ' + x.wk.label + ' ' + x.o.lang).toLowerCase(); });
  let only = null;
  const draw = () => {
    const q = $('lrFind').value.trim().toLowerCase(), words = q.split(/\s+/).filter(Boolean); let list, more = 0;
    const row = x => '<div class="lrItem lrRow lrSp"><span><b>' + lrEsc(x.o.label) + '</b><br><span class="lrMut">' + lrEsc(x.o.from + x.o.lang) + '</span></span>' + (lrHas(x.u) ? '<span class="lrChip">In your texts</span>' : gated() && x.o.ix.every(i => offerOf(MANIFEST[i].id) === 'soon') ? '<span class="lrChip">Forthcoming</span>' : '<button type="button" class="lrB" data-u="' + lrEsc(x.u) + '">Study this</button>') + '</div>';
    if (only) { list = U.filter(x => x.wk === only && words.every(w => x.h.includes(w))); }
    else if (words.length) list = U.filter(x => words.every(w => x.h.includes(w)));
    else list = null;
    if (list) { more = Math.max(0, list.length - 60); $('lrList').innerHTML = (only ? '<button type="button" class="lrLk" data-back>Back to all works</button>' : '') + (list.slice(0, 60).map(row).join('') || '<p class="lrMut">Nothing by that name yet.</p>') + (more ? '<p class="lrMut">' + fmtN(more) + ' more. Type a few letters to find one.</p>' : ''); }
    else {
      const by = {}; WORKS.forEach((w, i) => (by[w.language] = by[w.language] || []).push(i));
      $('lrList').innerHTML = Object.keys(by).sort().map(l => '<h3>' + lrEsc(l) + '</h3>' + by[l].map(i => { const w = WORKS[i], x = U.find(y => y.u === w.key); return x ? row(x) : '<div class="lrItem lrRow lrSp"><span><b>' + lrEsc(w.label) + '</b><br><span class="lrMut">' + fmtN(new Set(w.indices.map(j => lrUnitOf(MANIFEST[j]))).size) + ' separate texts</span></span><button type="button" class="lrB" data-w="' + i + '">Choose one</button></div>'; }).join('')).join('');
    }
    $('lrList').querySelectorAll('[data-u]').forEach(b => b.onclick = () => { const o = lrUnit(b.dataset.u); lrOffer = { u: b.dataset.u, step: 'where', back: 'add' }; lrGo('offer'); });
    $('lrList').querySelectorAll('[data-w]').forEach(b => b.onclick = () => { only = WORKS[+b.dataset.w]; $('lrFind').value = ''; draw(); $('lrFind').scrollIntoView({ block: 'start' }); });
    if ($('lrList').querySelector('[data-back]')) $('lrList').querySelector('[data-back]').onclick = () => { only = null; draw(); };
  };
  $('lrFind').oninput = draw; draw(); if (gated()) offerReady().then(() => { if ($('lrList') && !$('lrFind').value && !only) draw(); });
}
/* ---------- adding a text: whether, and from where ---------- */
let lrOffer = null, lrSaid = '', lrFresh = null;   // lrFresh: the unit just added, not yet read here   // {u, id, p: the Library's place, step: ask | where | parts, back}
const LR_NO = 'lrNotNow';          // on this device: texts answered "Not now", and the day
const lrNos = () => { try { return JSON.parse(localStorage.getItem(LR_NO)) || {}; } catch(e) { return {}; } };
/* The text open in the Library, when it is not in the queue and was not turned down today. */
function lrOfferFor(id){
  const m = id && manifestOf(id); if (!m || lrHeld(m)) return null;
  const u = lrUnitOf(m); if (!lrUnit(u) || lrNos()[u] === dayKey() || (gated() && offerOf(id) === 'soon')) return null;
  return { u, id, p: rpPosOf(id), step: 'ask', back: 'today' };
}
function lrOfferPage(){
  const o = lrOffer, U = o && lrUnit(o.u); if (!U) { lrTab = 'today'; return lrToday(); }
  const m = o.id && manifestOf(o.id), k = m ? U.ix.findIndex(i => MANIFEST[i].id === o.id) : 0, many = U.ix.length > 1;
  const at = m ? (many ? (m.part || m.titleEn || m.title) + ', ' : '') + 'sentence ' + (o.p + 1) : '';
  /* Offered on the way in from the Library, it waits its turn behind the text being studied. */
  const add = (u, id, p) => { const wait = o.back === 'today' && !!lrNow(); lrPut(u, id, p, wait);
    if (u !== o.u && lrLoose(o.u)) RP.th['_L|' + o.u] = Object.assign({}, RP.th['_L|' + o.u], { on: 0, t: Date.now() });
    lrOffer = null; lrFresh = u; lrSaid = lrEsc(lrUnit(u).label) + (wait ? ' is added to your reading queue. You will find it further down this page.' : ' is added to your reading queue.'); lrGo('today'); };
  const page = inner => lrShell('<div class="lrW lrN lrStack lrPad">' + inner + '</div>');
  const on = (s, f) => lrBox().querySelectorAll(s).forEach(b => b.onclick = () => f(b));
  const step = s => { o.step = s; lrRender(); window.scrollTo(0, 0); };
  if (o.step === 'ask') {
    const mine = lrMine().filter(u => !lrLoose(u));
    page('<h1>Do you want to add ' + lrEsc(U.label) + ' to your reading queue?</h1><p class="lrMut">' + lrEsc(U.from + U.lang) + '. It is the text you have open in the Library.</p>' +
      '<div class="lrRow"><button type="button" class="lrB lrGoB lrL" data-yes>Yes, add it</button><button type="button" class="lrB lrL" data-no>Not now</button></div>' +
      (mine.length ? '<p class="lrMut">In your queue: ' + mine.slice(0, 4).map(u => lrEsc(lrUnit(u).label)).join(', ') + (mine.length > 4 ? ' and ' + fmtN(mine.length - 4) + ' more' : '') + '.</p>' : ''));
    on('[data-yes]', () => step('where'));
    on('[data-no]', () => { const n = lrNos(), d = dayKey(); Object.keys(n).forEach(x => { if (n[x] !== d) delete n[x]; }); n[o.u] = d; try { localStorage.setItem(LR_NO, JSON.stringify(n)); } catch(e) {} lrOffer = null; lrGo('today'); });
    return;
  }
  if (o.step === 'where') {
    page('<p class="lrMut">' + lrEsc(U.label) + '</p><h1>Where do you want to start?</h1><div class="lrOpts"><button type="button" data-top>From the beginning</button>' +
      (many ? '<button type="button" data-pt>A certain part</button>' : lrLen(MANIFEST[U.ix[0]].id) > 10 ? '<button type="button" data-pt>From a certain part</button>' : '') +
      (m && (k > 0 || o.p > 0) ? '<button type="button" data-hr>From where I am in the Library: ' + lrEsc(at) + '</button>' : '') +
      '</div><button type="button" class="lrLk" data-bk>Back</button>');
    on('[data-top]', () => add(o.u, MANIFEST[U.ix[0]].id, 0)); on('[data-hr]', () => add(o.u, o.id, o.p)); on('[data-pt]', () => step('parts'));
    on('[data-bk]', () => { if (o.back === 'today') step('ask'); else { lrOffer = null; lrGo(o.back); } });
    return;
  }
  page('<p class="lrMut">' + lrEsc(U.label) + '</p><h1>Which part?</h1>' + (U.ix.length > 12 ? '<label class="lrMut" for="lrFind">Find a part</label><input id="lrFind" type="search" autocomplete="off">' : '') +
    '<div id="lrList">\u2026</div><button type="button" class="lrLk" data-bk>Back</button>');
  on('[data-bk]', () => step('where'));
  if (many) return lrOfferParts(U, add);
  lrOfferCuts(U, add);
}
function lrOfferParts(U, add){   // a work in parts: start at one, or study that one alone
  const f = $('lrFind'), draw = () => {
    const q = f ? f.value.trim().toLowerCase().split(/\s+/).filter(Boolean) : [];
    const L = U.ix.filter(i => { const x = MANIFEST[i], t = [x.group, x.part, x.titleEn, x.title].join(' ').toLowerCase(); return q.every(w => t.includes(w)); });
    let g = '';
    $('lrList').innerHTML = L.slice(0, 80).map(i => { const x = MANIFEST[i], hd = x.group && x.group !== g && x.group !== U.label ? '<h3>' + lrEsc(g = x.group) + '</h3>' : '';
      return hd + '<div class="lrItem lrStack"><span><b>' + lrEsc(x.part || x.titleEn || x.title) + '</b><br><span class="lrMut">' + lrS(lrLen(x.id), 'sentence') + '</span></span>' + (gated() && offerOf(x.id) === 'soon' ? '<span class="lrChip">Forthcoming</span>' :
        '<div class="lrRow"><button type="button" class="lrB" data-from="' + i + '">Start here and read on</button><button type="button" class="lrB" data-only="' + i + '">Only this part</button></div>') + '</div>'; }).join('') +
      (L.length ? '' : '<p class="lrMut">No part by that name.</p>') + (L.length > 80 ? '<p class="lrMut">' + fmtN(L.length - 80) + ' more. Type a few letters to find one.</p>' : '');
    $('lrList').querySelectorAll('[data-from]').forEach(b => b.onclick = () => add(U.u, MANIFEST[+b.dataset.from].id, 0));
    $('lrList').querySelectorAll('[data-only]').forEach(b => b.onclick = () => { const x = MANIFEST[+b.dataset.only]; add(lrPartUnit(x), x.id, 0); });
  };
  if (f) f.oninput = draw; draw();
}
async function lrOfferCuts(U, add){   // a text in one piece: its scenes, or stretches of about a page
  const tick = lrBusy, m = MANIFEST[U.ix[0]]; let s, rec;
  try { [s, rec] = await Promise.all([lrStory(U.ix[0]), lrRecaps(m)]); } catch(e) { if (tick === lrBusy) $('lrList').textContent = 'Could not load the text just now.'; return; }
  if (tick !== lrBusy || !$('lrList')) return;
  const seg = rec && rec[m.id], c = lrCuts(s, seg);
  $('lrList').innerHTML = c.slice(0, -1).filter(a => a < s.sentences.length).map((a, k) => { const en = lrEn(s.sentences[a]).replace(/\s+/g, ' ');
    return '<div class="lrItem lrRow lrSp"><span><b>' + lrEsc(seg && seg[k] && seg[k].name || 'Sentences ' + (a + 1) + '\u2013' + c[k + 1]) + '</b><br><span class="lrMut">' + lrEsc(en.length > 90 ? en.slice(0, 88).replace(/\s\S*$/, '') + ' \u2026' : en) + '</span></span><button type="button" class="lrB" data-a="' + a + '">Start here</button></div>'; }).join('');
  $('lrList').querySelectorAll('[data-a]').forEach(b => b.onclick = () => add(U.u, m.id, +b.dataset.a));
}
let lrLangSel = '';
function lrWordsPage(){
  const all = lrWords(), langs = [...new Set(all.map(k => k.split('|')[1]))].sort(); if (!langs.includes(lrLangSel)) lrLangSel = '';
  const ks = lrWords(lrLangSel).sort((a, b) => RP.th[a].due < RP.th[b].due ? -1 : 1), due = lrDue(lrLangSel), td = dayKey();
  lrShell('<div class="lrW lrN lrStack lrPad"><h1>Words</h1><p class="lrMut">Every word you look up while studying is kept here and comes back for review: after a day, then three days, a week, two weeks, a month. A miss brings it back sooner.</p>' +
    (langs.length > 1 ? '<div class="lrRow">' + [''].concat(langs).map(l => '<button type="button" class="lrB' + (l === lrLangSel ? ' lrGoB' : '') + '" data-l="' + lrEsc(l) + '">' + (lrEsc(l) || 'All') + '</button>').join('') + '</div>' : '') +
    (ks.length ? '<button type="button" class="lrB lrGoB lrL" data-rv>' + (due.length ? 'Review ' + fmtN(due.length) + ' due now' : 'Practise anyway') + '</button><div>' + ks.slice(0, 200).map(k => { const o = RP.th[k], d = daysBetween(td, o.due); return '<div class="lrWd"><span><span class="lrO" dir="auto">' + lrEsc(o.f) + '</span>' + (o.r ? '<br><span class="lrTr">' + lrEsc(o.r) + '</span>' : '') + '</span><span>' + lrEsc(o.g) + '</span><span class="lrChip">' + LR_LEVEL[o.b] + ', ' + (d <= 0 ? 'due now' : d === 1 ? 'tomorrow' : 'in ' + d + ' days') + '</span><button type="button" class="lrLk" data-x="' + lrEsc(k) + '" aria-label="Remove ' + lrEsc(o.f) + '">Remove</button></div>'; }).join('') + '</div>' + (ks.length > 200 ? '<p class="lrMut">Showing the 200 due soonest, of ' + fmtN(ks.length) + '.</p>' : '')
      : '<p class="lrNote">No words yet. Tap any word while you are studying a text and it will appear here.</p>') + '</div>');
  lrBox().querySelectorAll('[data-l]').forEach(b => b.onclick = () => { lrLangSel = b.dataset.l; lrRender(); });
  lrBox().querySelectorAll('[data-x]').forEach(b => b.onclick = () => { RP.th[b.dataset.x] = { t: Date.now(), x: 1 }; rpSave(); lrRender(); });
  if (lrBox().querySelector('[data-rv]')) lrBox().querySelector('[data-rv]').onclick = () => lrReview((due.length ? due : ks).slice(0, 12), () => { lrTab = 'words'; if (history.state && history.state.lr) { history.replaceState(null, ''); } lrGo('words'); });
}

/* ---------- a sitting ---------- */
async function lrSit(u, plain){
  lrPush(); lrFresh = null;
  const P = lrPlace(u); lrPut(u, P.m.id, P.p);   // now the text on top of the list
  lrStep('Opening ' + lrEsc(P.U.label), 0, 1, '');
  const tick = ++lrBusy; let s, rec;
  try { [s, rec] = await Promise.all([lrStory(P.mi), lrRecaps(P.m)]); }
  catch(e) { if (tick === lrBusy) lrStep('', 0, 1, '<h1>This text could not be loaded</h1><p>Your place is safe. Check your connection and try again.</p>'); return; }
  if (tick !== lrBusy) return;
  if (P.p >= s.sentences.length && s._full) return lrGate(P, s);
  const go = () => lrRead({ unit: u, mi: P.mi, from: P.p, to: Math.min(lrCuts(s, rec && rec[P.m.id]).find(c => c > P.p), s.sentences.length), plain });
  const prev = () => {
    const b = !plain && P.done ? lrBefore(P, s, rec) : null; if (!b) return go();
    lrStep('Before you read', 1, 3, '<h1>' + b.h + '</h1><p class="lrQ">' + lrEsc(b.t) + '</p><button type="button" class="lrB lrGoB lrL" data-n>Read on from sentence ' + (P.p + 1) + '</button>');
    lrBox().querySelector('[data-n]').onclick = go;
  };
  const due = plain ? [] : lrDue(P.U.lang).slice(0, 8);
  if (due.length) lrReview(due, prev, s); else prev();
}
function lrGate(P, s){
  const t = tierNow(), free = t === 'free' && !(codeInfo() || {}).scope;
  lrStep(lrEsc(P.U.label), 1, 1, '<h1>This is the end of the opening</h1><p>You have read the first ' + s.sentences.length + ' of ' + s._full + ' sentences. Your place is kept.</p>' + (free ? '<p>Your sign-up includes one whole text. Do you want it to be ' + lrEsc(P.U.w.label) + '? Your choice is final.</p><button type="button" class="lrB lrGoB lrL" data-ch>Make it my text</button><p data-msg aria-live="polite"></p>' : '<button type="button" class="lrB lrGoB lrL" data-pl>See the ways to read the rest</button>'));
  const c = lrBox().querySelector('[data-ch]'), p = lrBox().querySelector('[data-pl]');
  if (p) p.onclick = previewGoPlans;
  if (c) c.onclick = async () => { if (!c.dataset.sure) { c.dataset.sure = 1; c.textContent = 'Yes, choose ' + P.U.w.label; return; } await previewChoose(P.m, c, lrBox().querySelector('[data-msg]')); if ((codeInfo() || {}).scope) lrSit(P.U.u, true); };
}
/* The reader's own page, showing only this stretch. */
async function lrRead(o){
  lrPush(); const tick = ++lrBusy; let s; try { s = await lrStory(o.mi); } catch(e) { lrGo('today'); return; }
  if (tick !== lrBusy) return;
  if (o.from >= s.sentences.length) return lrGate(lrPlace(o.unit), s);
  o.to = Math.min(o.to || s.sentences.length, s.sentences.length);
  if (lrLibId == null && story) lrLibId = story.id;
  LR = Object.assign({ cur: o.from, start: o.from, id: s.id, met: new Map() }, o);
  document.body.classList.remove('lrOn'); document.body.classList.add('lrRead'); lrBox().innerHTML = '';
  document.body.classList.toggle('lrFirst', o.from === 0);
  loadStory(s); lrShow(false);
}
function lrShow(scroll){
  if (!LR) return; lrApply();
  if (!LR.again) { focusSent(LR.cur, false); const el = sentEl(LR.cur); if (el && scroll) el.scrollIntoView({ block: 'center', behavior: 'smooth' }); else window.scrollTo(0, 0); }
  else { focusedIdx = -1; window.scrollTo(0, 0); }
  const n = LR.to - LR.start, k = LR.cur - LR.start;
  $('lrBarIn').innerHTML = '<button type="button" id="lrStopB">' + (LR.again ? 'Close' : 'Stop here') + '</button>' + (LR.again ? '<span class="lrWhere">Your place is not moved</span>' : lrSegs(k, n) + '<span class="lrWhere">' + (LR.cur + 1) + ' of ' + (story._full || story.sentences.length) + '</span>');
  $('lrStopB').onclick = lrStop;
  $('lrFoot').innerHTML = LR.again ? '<button type="button" class="lrGoB" id="lrNx">Done</button>' : (LR.cur > LR.start ? '<button type="button" id="lrBk">Back one</button>' : '<span></span>') + '<button type="button" class="lrGoB" id="lrNx">' + (LR.cur + 1 < LR.to ? 'Next sentence' : 'Finish this part') + '</button>';
  $('lrNx').onclick = lrNext; if ($('lrBk')) $('lrBk').onclick = () => { LR.cur--; lrPut(LR.unit, LR.id, LR.cur); lrShow(true); };
}
/* Called after every drawing of the text (a script or English switch redraws it). */
function lrApply(){
  if (!LR || !story || story.id !== LR.id) return;
  let last = -1; const lo = LR.again ? LR.from : LR.start - 1, hi = LR.again ? LR.to - 1 : LR.cur;
  Array.from($('text').children).forEach(el => {
    if (el.dataset.i !== undefined) { last = +el.dataset.i; el.classList.toggle('lrOld', !LR.again && last < LR.cur); }
    el.classList.toggle('lrHide', el.classList.contains('sent') || el.classList.contains('ownerInsert') ? last < lo || last > hi || (el.classList.contains('ownerInsert') && !LR.again && last >= LR.cur) : /\bpv/.test(el.className));
  });
}
function lrNext(){
  if (!LR) return; if (LR.again) return lrStop();
  try { stopSpeech(); if (speakingIdx >= 0) setSpeakingIdx(-1); hidePop(); } catch(e) {}
  lrMark(story, LR.cur); LR.cur++; lrPut(LR.unit, LR.id, LR.cur); if (LR.cur > visitFurthest) visitFurthest = LR.cur - 1;
  if (LR.cur < LR.to) return lrShow(true);
  const o = LR, s = story; LR = null; lrBusy++;
  if (o.plain) return lrDone(o, null);
  lrRecaps(manifestOf(o.id)).then(rec => {
    const Q = lrQuiz(s, o, rec && rec[o.id]); if (!Q.length) return lrDone(o, null);
    lrStep('You finished this part', 2, 3, '<h1>A few questions?</h1><p class="lrQ">' + (Q.length === 1 ? 'One question' : Q.length + ' questions') + ' on what you just read' + (o.met.size ? ' and the words you looked up' : '') + '.</p><div class="lrRow"><button type="button" class="lrB lrGoB" data-y>Start the quiz</button><button type="button" class="lrLk" data-n>Not today</button></div>');
    lrBox().querySelector('[data-y]').onclick = () => lrAsk(Q, (r, n) => lrDone(o, [r, n]), 'Quiz');
    lrBox().querySelector('[data-n]').onclick = () => lrDone(o, null);
  });
}
function lrDone(o, r){
  const P = lrPlace(o.unit), met = [...o.met.values()], g = P.U.whole && goalState(P.U.wk);
  const gate = P.p > 0 && P.p < P.n && (() => { const x = STORIES.find(y => y.id === P.m.id); return gated() && openingOnly(P.m) && x && x.sentences.length > PREVIEW_N && P.p >= PREVIEW_N; })();
  lrStep('Done', 3, 3, '<h1>' + (P.fin ? 'You have read all of ' + lrEsc(P.U.label) : P.p === 0 && P.done ? lrEsc('\u201c' + (manifestOf(o.id).part || manifestOf(o.id).titleEn) + '\u201d is finished') : 'That is ' + lrS(o.to - o.from, 'more sentence') + ' read') + '</h1>' +
    (r ? '<p class="lrQ">' + r[0] + ' of ' + r[1] + ' right.' + (r[0] < r[1] ? ' Words you missed will come back.' : '') + '</p>' : '') +
    (met.length ? '<p>New in your words: ' + met.slice(0, 12).map(w => '<b dir="auto">' + lrEsc(w.f) + '</b> ' + lrEsc(w.g ? '(' + w.g + ')' : '')).join(', ') + '.</p>' : '') + (g ? '<p>' + lrEsc(g.text) + '</p>' : '') +
    (P.fin ? '' : '<p class="lrNote">Next time, Learning opens here: ' + lrEsc((lrPartName(P) ? lrPartName(P) + ', ' : '') + lrAt(P)) + '.</p>') +
    '<div class="lrRow"><button type="button" class="lrB lrGoB" data-h>Back to Today</button>' + (P.fin ? '' : '<button type="button" class="lrB" data-k>Keep reading</button>') + '</div>');
  lrBox().querySelector('[data-stop]').textContent = 'Close'; lrBox().querySelector('[data-h]').onclick = lrStop;
  if (lrBox().querySelector('[data-k]')) lrBox().querySelector('[data-k]').onclick = () => gate ? lrSit(o.unit, true) : lrSit(o.unit, o.plain);
}

/* ---------- questions: made from the text's own glossary and translations ---------- */
const lrSame = (a, b) => { const t = x => x.toLowerCase().split(/[^a-z]+/).filter(y => y.length > 1 && !LR_SMALL.has(y)); const B = t(b); return a.toLowerCase() === b.toLowerCase() || t(a).some(x => B.some(y => x === y || (x.length > 4 && y.length > 4 && x.slice(0, 5) === y.slice(0, 5)))); };
function lrPick(a, pool, n){ const out = []; for (const g of lrShuf(pool)) { if (g && !lrSame(g, a) && !out.some(o => lrSame(o, g))) out.push(g); if (out.length === n) break; } return out; }
function lrWordQ(w, k, pool, s){
  const alt = lrPick(w.g, pool, 3); if (alt.length < 2 || !w.g) return null;
  const x = s && w.i != null && s.id === w.sid && s.sentences[w.i];
  return { q: 'What does this word mean?', big: w.f, sub: w.r, ctx: x && x.t.length < 260 ? lrOrig(s, x, w.f) : '', a: w.g, o: lrShuf([w.g].concat(alt)), k };
}
function lrReview(keys, end, s){
  lrPush(); s = s || story;
  const Q = keys.map(k => {
    const o = RP.th[k], lang = k.split('|')[1], g = lrShort(o.g, '', '') || o.g, src = STORIES.find(x => x.id === o.s && x.glossary) || (s && s.language === lang ? s : null);
    const pool = (src && src.language === lang ? lrGood(src).map(w => w.g) : []).concat(lrWords(lang).map(z => lrShort(RP.th[z].g, '', '')).filter(lrFit));
    return lrWordQ({ f: o.f, r: o.r, g, i: o.i, sid: o.s }, k, pool, src) || { q: 'What does this word mean?', big: o.f, sub: o.r, reveal: g, k };
  });
  lrAsk(Q, end, 'Words that are due');
}
function lrQuiz(s, o, rec){
  const Q = [], ids = []; for (let i = o.from; i < o.to; i++) ids.push(i);
  const good = lrGood(s), pool = good.map(w => w.g), here = good.filter(w => ids.some(i => lrItems(s, i).some(y => y.key === w.key)));
  const seg = (rec || []).find(g => g.q && g.upTo > o.from && g.upTo <= o.to);
  if (seg) Q.push(seg.o ? { q: seg.q, a: seg.a, o: lrShuf([seg.a].concat(seg.o)) } : { q: seg.q, reveal: seg.a });
  const met = [...o.met.values()].filter(w => lrFit(w.g)), pick = [...new Map(met.concat(lrShuf(here)).map(w => [w.key, w])).values()];
  const at = w => { const i = ids.find(j => lrItems(s, j).some(y => y.key === w.key)); return Object.assign({}, w, { i: i == null ? w.i : i, sid: s.id }); };
  const wk = w => { const k = lrWk(s.language || '', w.key); return RP.th[k] && !RP.th[k].x ? k : null; };
  pick.splice(0, 2).map(at).forEach(w => { const q = lrWordQ(w, wk(w), pool, s); if (q) Q.push(q); });
  // a gap to fill, or (in a glyph text) the word for a meaning
  const gw = lrShuf(pick.filter(w => here.includes(w)))[0];
  if (gw) {
    const w = at(gw), x = s.sentences[w.i], alt = lrShuf(good.filter(y => y.key !== w.key && y.f !== w.f && !lrSame(y.g, w.g))).slice(0, 2);
    if (alt.length === 2) {
      const show = y => ({ t: y.f, r: y.r });
      if (!x.words && x.t.length < 300 && x.t.includes(w.f)) Q.push({ q: 'Which word is missing?', ctx: lrOrig(s, { t: x.t }, w.f).replace(/<mark>.*?<\/mark>/, '<span class="lrGap"></span>'), hint: lrEn(x), a: w.f, oo: lrShuf([w].concat(alt)).map(show), k: wk(w) });
      else Q.push({ q: 'Which word means \u201c' + w.g + '\u201d?', a: w.f, oo: lrShuf([w].concat(alt)).map(show), k: wk(w) });
    }
  }
  const okS = i => { const e = lrEn(s.sentences[i]); return e.length > 12 && e.length < 260; };
  const c = lrShuf(ids.filter(okS))[0];
  if (c != null) { const near = lrShuf(s.sentences.map((_, i) => i).filter(i => i !== c && i < o.to && i > c - 12 && okS(i) && lrEn(s.sentences[i]) !== lrEn(s.sentences[c]))).slice(0, 2); if (near.length === 2) Q.push({ q: 'What does this say?', ctx: lrOrig(s, s.sentences[c]), a: lrEn(s.sentences[c]), o: lrShuf([c].concat(near)).map(i => lrEn(s.sentences[i])) }); }
  const toks = i => { const x = s.sentences[i]; return x.words ? x.words.map(w => lrItemW(s, w, i)).filter(w => w.f && !w.num).map(w => ({ t: w.f, r: w.r })) : x.t.trim().split(/\s+/).map(t => ({ t, r: '' })); };
  const sh = ids.filter(i => i !== c).map(i => ({ i, k: toks(i) })).filter(x => x.k.length >= 3 && x.k.length <= 9 && new Set(x.k.map(y => y.t)).size > 2).sort((a, b) => a.k.length - b.k.length)[0];
  if (sh) Q.push({ q: 'Put the words back in order', hint: lrEn(s.sentences[sh.i]), ord: sh.k, a: sh.k.map(y => y.t).join(' '), rtl: !!s.rtl });
  return Q;
}
function lrAsk(Q, end, title){
  let i = 0, right = 0; lrBusy++;
  const face = y => '<span class="lrO' + lrV(y.t) + '" dir="auto">' + lrEsc(y.t) + '</span>' + (y.r ? '<span class="lrTr">' + lrEsc(y.r) + '</span>' : '');
  (function next(){
    if (i >= Q.length) return end(right, Q.length);
    const q = Q[i];
    lrStep(title + ', ' + (i + 1) + ' of ' + Q.length, i, Q.length, (q.big ? '<div><h1 class="lrO lrBigW' + lrV(q.big) + '" dir="auto">' + lrEsc(q.big) + '</h1>' + (q.sub ? '<p class="lrTr">' + lrEsc(q.sub) + '</p>' : '') + '</div><p>' + q.q + '</p>' : '<h2>' + lrEsc(q.q) + '</h2>') + (q.ctx ? '<div class="lrCtx">' + q.ctx + '</div>' : '') + (q.hint ? '<p class="lrHint">' + lrEsc(q.hint) + '</p>' : '') +
      (q.reveal ? '<button type="button" class="lrB lrL" data-sh>Show the answer</button>' : q.ord ? '<div class="lrSlot"' + (q.rtl ? ' dir="rtl"' : '') + '></div><div class="lrTiles"' + (q.rtl ? ' dir="rtl"' : '') + '></div>' :
        '<div class="lrOpts">' + (q.oo || q.o).map((o, j) => '<button type="button" data-o="' + j + '">' + (q.oo ? face(o) : lrEsc(o)) + '</button>').join('') + '</div>') + '<div class="lrStack" data-fb role="status"></div>');
    const B = lrBox(), fb = B.querySelector('[data-fb]');
    const on = () => { i++; next(); };
    const res = ok => {
      if (ok) right++; if (q.k) lrScore(q.k, ok);
      fb.innerHTML = '<div class="lrNote"><b>' + (ok ? 'Right.' : 'Not quite.') + '</b> ' + (ok ? '' : (q.ord ? 'It runs: ' : 'It is: ') + '<span dir="auto">' + lrEsc(q.a) + '</span>') + '</div><button type="button" class="lrB lrGoB lrL" data-nx>Next</button>';
      const n = fb.querySelector('[data-nx]'); n.onclick = on; n.focus({ preventScroll: true }); n.scrollIntoView({ block: 'nearest' });
    };
    if (q.reveal) B.querySelector('[data-sh]').onclick = e => { e.target.remove(); fb.innerHTML = '<div class="lrNote">' + lrEsc(q.reveal) + '</div><div class="lrRow"><button type="button" class="lrB lrGoB" data-ok>I had it</button><button type="button" class="lrB" data-no>Not quite</button></div>'; fb.querySelector('[data-ok]').onclick = () => { right++; if (q.k) lrScore(q.k, true); on(); }; fb.querySelector('[data-no]').onclick = () => { if (q.k) lrScore(q.k, false); on(); }; };
    else if (q.ord) {
      const mix = lrShuf(q.ord.map((_, j) => j)), pick = [], S = B.querySelector('.lrSlot'), T = B.querySelector('.lrTiles');
      const draw = () => {
        S.innerHTML = pick.map((j, n) => '<button type="button" data-r="' + n + '">' + face(q.ord[j]) + '</button>').join(''); T.innerHTML = mix.filter(j => !pick.includes(j)).map(j => '<button type="button" data-t="' + j + '">' + face(q.ord[j]) + '</button>').join('');
        const full = pick.length === q.ord.length;
        S.querySelectorAll('button').forEach(b => { b.disabled = full; b.onclick = () => { pick.splice(+b.dataset.r, 1); draw(); }; });
        T.querySelectorAll('button').forEach(b => b.onclick = () => { pick.push(+b.dataset.t); draw(); if (pick.length === q.ord.length) res(pick.map(j => q.ord[j].t).join(' ') === q.a); });
      }; draw();
    } else B.querySelectorAll('[data-o]').forEach(b => b.onclick = () => {
      const val = j => q.oo ? q.oo[j].t : q.o[j], ok = val(+b.dataset.o) === q.a;
      B.querySelectorAll('[data-o]').forEach(z => { z.disabled = true; if (val(+z.dataset.o) === q.a) z.classList.add('ok'); }); if (!ok) b.classList.add('no'); res(ok);
    });
  })();
}

/* ---------- crossing between the two places ---------- */
function lrEnter(ask){ document.body.classList.add('lrOn'); if (!MANIFEST.length) { lrBox().innerHTML = ''; return; } lrCarry(); lrOffer = ask && story ? lrOfferFor(story.id) : null; lrTab = lrOffer ? 'offer' : 'today'; LR = null; lrRender(); window.scrollTo(0, 0); }
function lrLeave(){
  if (LR || lrBox().querySelector('.lrTop')) try { if (history.state && history.state.lr) history.replaceState(null, ''); } catch(e) {}
  LR = null; lrBusy++; document.body.classList.remove('lrOn', 'lrRead', 'lrFirst'); lrBox().innerHTML = '';
  const id = lrLibId; lrLibId = null;
  if (id && story && story.id !== id) { const i = MANIFEST.findIndex(m => m.id === id); if (i >= 0) { fillLibrary(i); loadEntryByIndex(i); } }
  else if (story && MANIFEST.length) loadStory(story);
}
/* In the Library, one quiet line under the title: this text in Learning. */
function lrStudyLine(box){
  const m = rpCtx && manifestOf(rpCtx.id); if (!m) { box.style.display = 'none'; box.innerHTML = ''; return; }
  const own = lrHeld(m), u = own || lrUnitOf(m), P = own ? lrPlace(u) : null, U = lrUnit(u); if (!U) return;
  const k = U.ix.findIndex(i => MANIFEST[i].id === m.id), pos = rpPosOf(m.id);
  box.style.display = '';
  box.innerHTML = P ? '<span>In Learning you are ' + (P.fin ? 'finished with ' + lrEsc(U.label) : 'at ' + lrEsc((lrPartName(P) ? lrPartName(P) + ', ' : '') + lrAt(P))) + '.</span> <button type="button" class="rdBtn" data-op>Open Learning</button>'
    : '<button type="button" class="rdBtn" data-st>Study ' + lrEsc(U.label) + '</button>' + (k > 0 || pos > 1 ? ' <button type="button" class="rdBtn" data-hr>Study it from here</button>' : '');
  const on = (s, f) => { const b = box.querySelector(s); if (b) b.onclick = f; };
  on('[data-op]', () => { lrPut(u, P.m.id, P.p); setMode2(true); });
  on('[data-st]', () => { lrPut(u, MANIFEST[U.ix[0]].id, 0); setMode2(true); });
  on('[data-hr]', () => { lrPut(u, m.id, rpPosOf(m.id)); setMode2(true); });
}

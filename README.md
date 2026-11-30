<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Sandi Rahasia</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#F2F4F8; --surface:#FFFFFF; --ink:#14213D; --muted:#5A6580; --line:#C9D0DC;
  --accent:#3A3FBF; --accent-ink:#FFFFFF; --accent-soft:#E3E5FA; --ok:#CFF2E3; --ok-line:#2E9E73; --err:#B3261E;
  box-sizing:border-box; padding-top:env(safe-area-inset-top,0px); padding-bottom:env(safe-area-inset-bottom,0px);
  color-scheme:light;
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
    --bg:#101624; --surface:#182036; --ink:#E6EAF4; --muted:#9AA6C2; --line:#2C3756;
    --accent:#8E9BFF; --accent-ink:#101624; --accent-soft:#252F57; --ok:#1B3A33; --ok-line:#57D1A2; --err:#FF8A80; color-scheme:dark;
  }
}
:root[data-theme="dark"]{
  --bg:#101624; --surface:#182036; --ink:#E6EAF4; --muted:#9AA6C2; --line:#2C3756;
  --accent:#8E9BFF; --accent-ink:#101624; --accent-soft:#252F57; --ok:#1B3A33; --ok-line:#57D1A2; --err:#FF8A80; color-scheme:dark;
}
html{scroll-padding-top:env(safe-area-inset-top,0px)}
*,*::before,*::after{box-sizing:inherit}
body{margin:0;background:var(--bg);color:var(--ink);font-family:"Figtree",system-ui,-apple-system,"Segoe UI",sans-serif;line-height:1.55;font-size:16px}
main{max-width:660px;margin:0 auto;padding:28px 18px 56px}
h1{font-size:clamp(2rem,7vw,2.8rem);line-height:1.05;margin:0 0 8px;font-weight:800;letter-spacing:-.02em}
.sub{margin:0 0 26px;color:var(--muted);max-width:46ch}
.tabs{display:flex;gap:4px;border-bottom:2px solid var(--line);margin-bottom:20px;overflow-x:auto}
.tab{background:none;border:0;padding:10px 14px;font:inherit;font-weight:600;color:var(--muted);cursor:pointer;border-bottom:3px solid transparent;margin-bottom:-2px;white-space:nowrap}
.tab[aria-selected="true"]{color:var(--ink);border-bottom-color:var(--accent)}
label{display:block;font-weight:600;margin:0 0 6px}
textarea,input[type=text],input[type=number]{width:100%;font:inherit;color:var(--ink);background:var(--surface);border:1.5px solid var(--line);border-radius:8px;padding:10px 12px}
textarea{min-height:96px;resize:vertical}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.keys{display:flex;gap:14px;flex-wrap:wrap;margin:16px 0}
.keys>div{flex:1 1 140px}
.hint{font-size:.88rem;color:var(--muted);margin:6px 0 0}
.row{display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 22px}
.btn{font:inherit;font-weight:600;padding:11px 20px;border-radius:8px;border:1.5px solid var(--accent);cursor:pointer;background:var(--accent);color:var(--accent-ink)}
.btn.ghost{background:transparent;color:var(--accent)}
.btn:active{transform:translateY(1px)}
.strip-wrap{overflow-x:auto;margin:0 0 22px;padding-bottom:4px}
.strip{display:grid;grid-template-columns:repeat(26,minmax(1.55rem,1fr));min-width:44rem;text-align:center;font-weight:600;border:1.5px solid var(--line);border-radius:8px;overflow:hidden;background:var(--surface)}
.strip span{padding:5px 0}
.strip .top{color:var(--muted);border-bottom:1.5px solid var(--line)}
.strip .bot{background:var(--accent-soft);color:var(--ink)}
.cap{font-size:.88rem;color:var(--muted);margin:0 0 6px}
.out{border-left:5px solid var(--accent);background:var(--surface);padding:14px 16px;border-radius:0 8px 8px 0;margin-bottom:14px}
.out.ok{border-left-color:var(--ok-line);background:var(--ok)}
.out p{margin:0;font-size:1.25rem;font-weight:600;overflow-wrap:anywhere;white-space:pre-wrap}
.out .empty{font-weight:400;font-size:1rem;color:var(--muted)}
.err{color:var(--err);font-weight:600;margin:0 0 14px}
details{margin-top:18px;border-top:1.5px solid var(--line);padding-top:12px}
summary{cursor:pointer;font-weight:600}
ol{padding-left:1.3rem;margin:10px 0 0}
li{margin:4px 0;overflow-wrap:anywhere}
.toast{min-height:1.4em;font-size:.9rem;color:var(--muted);margin:0}
.top-bar{display:flex;justify-content:flex-end;margin-bottom:6px}
.theme{background:none;border:1.5px solid var(--line);color:var(--muted);border-radius:8px;padding:5px 10px;font:inherit;font-size:.88rem;cursor:pointer}
.mic-row{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:10px 0 0}
.btn.mic.on{background:var(--err);border-color:var(--err);color:#fff}
.mic-status{font-size:.9rem;color:var(--muted)}
[hidden]{display:none!important}
</style>
</head>
<body>
<main>
  <div class="top-bar"><button class="theme" id="theme" type="button">Ganti tema</button></div>
  <h1>Sandi Rahasia</h1>
  <p class="sub">Ubah ucapanmu jadi kode, lalu kembalikan lagi ke huruf semula. Pakai konsep modulo dari matematika diskrit.</p>

  <div class="tabs" role="tablist" aria-label="Pilih sandi">
    <button class="tab" role="tab" data-c="caesar" aria-selected="true">Caesar</button>
    <button class="tab" role="tab" data-c="vig" aria-selected="false">Vigenère</button>
    <button class="tab" role="tab" data-c="affine" aria-selected="false">Affine</button>
  </div>

  <label for="inp">Ucapanmu</label>
  <textarea id="inp" placeholder="Contoh: Halo, apa kabar?">Halo, apa kabar?</textarea>
  <div class="mic-row">
    <button class="btn ghost mic" id="mic" type="button" aria-pressed="false">Bicara lewat mikrofon</button>
    <span class="mic-status" id="micStatus" aria-live="polite"></span>
  </div>

  <div class="keys">
    <div data-for="caesar"><label for="k">Geser (k)</label><input type="number" id="k" value="3"><p class="hint">Tiap huruf digeser sejauh k. Rumus: C = (P + k) mod 26.</p></div>
    <div data-for="vig" hidden><label for="key">Kata kunci</label><input type="text" id="key" value="KUNCI" autocomplete="off"><p class="hint">Hanya huruf. Tiap huruf kunci jadi besar pergeserannya.</p></div>
    <div data-for="affine" hidden><label for="a">Nilai a</label><input type="number" id="a" value="5"><p class="hint">Harus relatif prima dengan 26.</p></div>
    <div data-for="affine" hidden><label for="b">Nilai b</label><input type="number" id="b" value="8"><p class="hint">Rumus: C = (a·P + b) mod 26.</p></div>
  </div>

  <div class="row">
    <button class="btn" id="enc" type="button">Enkripsi</button>
    <button class="btn ghost" id="dec" type="button">Dekripsi</button>
  </div>

  <div id="stripBox" class="strip-wrap" aria-label="Pemetaan huruf"></div>

  <p class="err" id="err" role="alert" hidden></p>

  <p class="cap" id="cap">Hasil</p>
  <div class="out" id="out"><p class="empty">Ketik pesan lalu tekan Enkripsi atau Dekripsi.</p></div>
  <div class="row" id="actions" hidden>
    <button class="btn ghost" id="copy" type="button">Salin hasil</button>
    <button class="btn" id="restore" type="button" hidden>Kembalikan ke normal</button>
  </div>
  <p class="toast" id="toast" aria-live="polite"></p>

  <div id="restoredBox" hidden>
    <p class="cap">Teks asli kembali</p>
    <div class="out ok"><p id="restored"></p></div>
  </div>

  <details id="stepsBox" hidden>
    <summary>Lihat langkah per huruf</summary>
    <ol id="steps"></ol>
  </details>
</main>

<script>
const $ = id => document.getElementById(id);
const mod = (n, m) => ((n % m) + m) % m;
const inv = a => { for (let i = 1; i < 26; i++) if (mod(a * i, 26) === 1) return i; return null; };
let cipher = 'caesar', snap = null, lastOut = '';

function params() {
  return {
    c: cipher,
    k: parseInt($('k').value, 10) || 0,
    key: $('key').value.replace(/[^a-z]/gi, '').toUpperCase(),
    a: parseInt($('a').value, 10),
    b: parseInt($('b').value, 10) || 0
  };
}

function transform(text, mode, p) {
  const enc = mode === 'enc';
  let ai = null;
  if (p.c === 'affine') {
    ai = Number.isNaN(p.a) ? null : inv(mod(p.a, 26));
    if (ai === null) return { err: 'Nilai a harus relatif prima dengan 26, misalnya 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, atau 25.' };
  }
  if (p.c === 'vig' && !p.key) return { err: 'Isi kata kunci dulu. Hanya huruf yang dipakai.' };
  let out = '', steps = [], j = 0;
  for (const ch of text) {
    if (!/[a-z]/i.test(ch)) { out += ch; continue; }
    const base = ch < 'a' ? 65 : 97, x = ch.charCodeAt(0) - base;
    let y, f;
    if (p.c === 'affine') {
      if (enc) { y = mod(p.a * x + p.b, 26); f = `(${p.a}·${x} + ${p.b}) mod 26`; }
      else { y = mod(ai * (x - p.b), 26); f = `${ai}·(${x} − ${p.b}) mod 26`; }
    } else {
      let s = p.k;
      if (p.c === 'vig') { s = p.key.charCodeAt(j % p.key.length) - 65; j++; }
      y = mod(enc ? x + s : x - s, 26);
      f = `(${x} ${enc ? '+' : '−'} ${s}) mod 26`;
    }
    out += String.fromCharCode(base + y);
    steps.push(`${ch.toUpperCase()} → ${x} → ${f} = ${y} → ${String.fromCharCode(65 + y)}`);
  }
  return { out, steps };
}

function renderStrip() {
  const box = $('stripBox');
  if (cipher === 'vig') { box.hidden = true; return; }
  const p = params();
  const ai = cipher === 'affine' ? (Number.isNaN(p.a) ? null : inv(mod(p.a, 26))) : 1;
  if (ai === null) { box.hidden = true; return; }
  let top = '', bot = '';
  for (let x = 0; x < 26; x++) {
    const y = cipher === 'caesar' ? mod(x + p.k, 26) : mod(p.a * x + p.b, 26);
    top += `<span class="top">${String.fromCharCode(65 + x)}</span>`;
    bot += `<span class="bot">${String.fromCharCode(65 + y)}</span>`;
  }
  box.innerHTML = `<div class="strip">${top}${bot}</div>`;
  box.hidden = false;
}

function showError(msg) { $('err').textContent = msg || ''; $('err').hidden = !msg; }

function show(res, mode) {
  $('restoredBox').hidden = true;
  $('toast').textContent = '';
  if (res.err) { showError(res.err); return false; }
  showError('');
  lastOut = res.out;
  $('cap').textContent = mode === 'enc' ? 'Hasil enkripsi' : 'Hasil dekripsi (teks asli)';
  $('out').innerHTML = '<p></p>';
  $('out').firstChild.textContent = res.out || '(kosong)';
  $('actions').hidden = false;
  $('restore').hidden = mode !== 'enc';
  const shown = res.steps.slice(0, 12);
  $('steps').innerHTML = '';
  shown.forEach(s => { const li = document.createElement('li'); li.textContent = s; $('steps').appendChild(li); });
  if (res.steps.length > shown.length) {
    const li = document.createElement('li'); li.textContent = `…dan ${res.steps.length - shown.length} huruf lainnya dengan cara yang sama.`; $('steps').appendChild(li);
  }
  $('stepsBox').hidden = res.steps.length === 0;
  return true;
}

$('enc').onclick = () => { const p = params(); const ok = show(transform($('inp').value, 'enc', p), 'enc'); snap = ok ? p : null; };
$('dec').onclick = () => { snap = null; show(transform($('inp').value, 'dec', params()), 'dec'); };
$('restore').onclick = () => {
  if (!snap) return;
  const r = transform(lastOut, 'dec', snap);
  if (r.err) { showError(r.err); return; }
  $('restored').textContent = r.out;
  $('restoredBox').hidden = false;
};
$('copy').onclick = async () => {
  let ok = false;
  try { await navigator.clipboard.writeText(lastOut); ok = true; }
  catch (e) {
    try { const t = document.createElement('textarea'); t.value = lastOut; document.body.appendChild(t); t.select(); ok = document.execCommand('copy'); t.remove(); } catch (e2) {}
  }
  $('toast').textContent = ok ? 'Tersalin.' : 'Gagal menyalin. Blok teksnya lalu salin manual.';
};

document.querySelectorAll('.tab').forEach(t => t.onclick = () => {
  cipher = t.dataset.c;
  document.querySelectorAll('.tab').forEach(x => x.setAttribute('aria-selected', x === t ? 'true' : 'false'));
  document.querySelectorAll('[data-for]').forEach(d => d.hidden = d.dataset.for !== cipher);
  showError(''); renderStrip();
});
['k', 'a', 'b'].forEach(id => $(id).addEventListener('input', renderStrip));

$('theme').onclick = () => {
  const root = document.documentElement;
  const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
  root.dataset.theme = dark ? 'light' : 'dark';
};

(function () {
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const btn = $('mic'), st = $('micStatus');
  if (!SR) { btn.disabled = true; st.textContent = 'Browser ini belum mendukung input suara. Coba Chrome atau Edge.'; return; }
  let rec = null, on = false;
  const setOn = v => { on = v; btn.classList.toggle('on', v); btn.setAttribute('aria-pressed', String(v)); btn.textContent = v ? 'Berhenti merekam' : 'Bicara lewat mikrofon'; };
  const msgs = {
    'not-allowed': 'Izin mikrofon ditolak. Izinkan akses mikrofon di browser, lalu coba lagi.',
    'service-not-allowed': 'Input suara tidak diizinkan di halaman ini. Coba buka web ini langsung di Chrome atau Edge.',
    'no-speech': 'Tidak ada suara terdeteksi. Coba bicara lagi.',
    'audio-capture': 'Mikrofon tidak ditemukan.',
    'network': 'Pengenalan suara butuh koneksi internet.'
  };
  btn.onclick = () => {
    if (on && rec) { rec.stop(); return; }
    let finalText = '', failed = false;
    try {
      rec = new SR();
      rec.lang = 'id-ID'; rec.interimResults = true; rec.continuous = false;
      rec.onstart = () => { setOn(true); st.textContent = 'Mendengarkan… silakan bicara.'; };
      rec.onresult = e => {
        let interim = ''; finalText = '';
        for (let i = 0; i < e.results.length; i++) {
          const t = e.results[i][0].transcript;
          if (e.results[i].isFinal) finalText += t; else interim += t;
        }
        $('inp').value = (finalText + interim).trim();
      };
      rec.onerror = e => { failed = true; st.textContent = msgs[e.error] || ('Gagal merekam (' + e.error + ').'); };
      rec.onend = () => {
        setOn(false);
        if (failed) return;
        const t = finalText.trim() || $('inp').value.trim();
        if (t) { $('inp').value = t; st.textContent = 'Selesai. Ucapanmu sudah dienkripsi di bawah.'; $('enc').click(); }
        else st.textContent = 'Tidak ada suara terdeteksi. Coba bicara lagi.';
      };
      rec.start();
    } catch (err) { setOn(false); st.textContent = 'Tidak bisa memulai mikrofon. Coba lagi sebentar.'; }
  };
})();

renderStrip();
</script>
</body>
</html>

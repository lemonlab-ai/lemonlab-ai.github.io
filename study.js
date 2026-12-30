const positions = [87,89,94,101,108,113,117,118,121,122,127,131,135,140,143,146,163,166,170,223,227];
const phrases = ["空中無色","無受想行識","無眼耳鼻舌身意","無色聲香味觸法","無眼界","乃至無意識界","無無明","無無明","亦無無明盡","亦無無明盡","乃至無老死","亦無老死盡","無苦集滅道","無智","亦無得","以無所得故","心無罣礙","無罣礙故","無有恐怖","無上呪","無等等呪"];
const el = id => document.getElementById(id);
let current = 0, clean = false;
const file = (n, transparent) => 'ink/' + String(n).padStart(3,'0') + (transparent ? '-clean' : '') + '.webp';
const buttons = positions.map((n,i) => {
  const b = document.createElement('button');
  b.setAttribute('aria-label', (i+1)+'番目の無');
  const image = new Image();
  image.src = file(n,true);
  image.alt = '';
  b.append(image);
  b.onclick = () => show(i);
  el('choices').append(b);
  return b;
});
function show(i) {
  current = (i + positions.length) % positions.length;
  el('glyph').src = file(positions[current],clean);
  el('glyph').alt = (current+1)+'番目の無';
  el('number').textContent = String(current+1).padStart(2,'0')+' / 21';
  el('phrase').textContent = phrases[current];
  buttons.forEach((b,j) => b.setAttribute('aria-pressed',String(j===current)));
}
el('before').onclick = () => show(current-1);
el('after').onclick = () => show(current+1);
el('paper').onclick = () => {
  clean = !clean;
  el('paper').textContent = clean ? '紙の色を戻す' : '紙の色を消す';
  el('paper').setAttribute('aria-pressed',String(clean));
  show(current);
};
show(0);

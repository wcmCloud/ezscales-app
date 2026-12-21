const cards = [...document.querySelectorAll('.grid article')];
const featured = cards.filter(card => card.hasAttribute('data-featured'));
const preview = document.querySelector('.preview');
const tablet = preview.querySelector('a');
const dialog = document.querySelector('dialog');
const filters = document.querySelector('.filters');
let current = cards.indexOf(featured[0]);
let enlarged;
let visible = cards;

function show(index, full = false) {
  const card = cards[index];
  const source = card.querySelector('img');
  const target = (full ? dialog : tablet).querySelector('img');
  target.src = source.src;
  target.alt = source.alt;
  if (full) {
    enlarged = index;
    dialog.querySelector('strong').textContent = card.querySelector('h3').textContent;
  } else {
    current = index;
    tablet.href = source.src;
    dots.forEach((button, i) => button.setAttribute('aria-pressed', featured[i] === card));
  }
}

function move(step, full) {
  const list = full ? visible : featured;
  const start = list.indexOf(cards[full ? enlarged : current]);
  show(cards.indexOf(list[(start + step + list.length) % list.length]), full);
}

const dots = featured.map(card => {
  const button = document.createElement('button');
  button.setAttribute('aria-label', card.querySelector('h3').textContent);
  button.onclick = () => show(cards.indexOf(card));
  preview.querySelector('.dots').append(button);
  return button;
});

for (const link of [tablet, ...document.querySelectorAll('article a')]) {
  link.onclick = event => {
    if (event.metaKey || event.ctrlKey || event.shiftKey) return;
    event.preventDefault();
    visible = link === tablet ? featured : cards.filter(card => !card.hidden);
    show(link === tablet ? current : cards.indexOf(link.closest('article')), true);
    dialog.showModal();
  };
}
dialog.querySelector('.close').onclick = () => dialog.close();
dialog.onclick = event => {
  if (event.target === dialog) dialog.close();
};

for (const area of [preview, dialog]) {
  const full = area === dialog;
  area.querySelectorAll('[data-step]').forEach(button => {
    button.onclick = () => move(Number(button.dataset.step), full);
  });
  area.onkeydown = event => {
    if (event.key === 'ArrowLeft') move(-1, full);
    if (event.key === 'ArrowRight') move(1, full);
  };
  let start;
  area.ontouchstart = event => { start = event.touches[0]; };
  area.ontouchend = event => {
    const end = event.changedTouches[0];
    const dx = end.clientX - start.clientX;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(end.clientY - start.clientY)) {
      move(dx < 0 ? 1 : -1, full);
    }
  };
}

for (const button of filters.children) {
  button.onclick = () => {
    for (const item of filters.children) item.setAttribute('aria-pressed', item === button);
    for (const card of cards) {
      card.hidden = button.textContent !== 'All' && card.dataset.category !== button.textContent;
    }
  };
}
show(current);
preview.querySelector('.controls').hidden = filters.hidden = false;

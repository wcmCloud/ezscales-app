const features = [...document.querySelectorAll('.feature')];
const menu = document.querySelector('.feature-menu');
const buttons = [...menu.querySelectorAll('button')];
const picker = document.querySelector('.feature-picker');
const select = picker.querySelector('select');
const preview = document.querySelector('.preview');
const tablet = preview.querySelector('.tablet');
const dialog = document.querySelector('dialog');

const screenshots = features.map(feature =>
  [...feature.querySelectorAll('.screenshot-links a')].map(link => ({
    href: link.href,
    alt: link.dataset.alt,
    title: link.textContent
  }))
);

let featureIndex = 0;
let screenshotIndex = 0;

function renderScreenshot() {
  const items = screenshots[featureIndex];
  const item = items[screenshotIndex];
  const count = items.length > 1 ? `${screenshotIndex + 1} of ${items.length}` : '';

  tablet.href = item.href;
  tablet.querySelector('img').src = item.href;
  tablet.querySelector('img').alt = item.alt;
  preview.querySelector('.count').textContent = count;
  preview.querySelector('.title').textContent = item.title;

  if (dialog.open) {
    dialog.querySelector('img').src = item.href;
    dialog.querySelector('img').alt = item.alt;
    dialog.querySelector('.count').textContent = count;
    dialog.querySelector('.title').textContent = item.title;
  }
}

function showFeature(index) {
  featureIndex = index;
  screenshotIndex = 0;
  select.selectedIndex = index;
  features.forEach((feature, position) => {
    feature.hidden = position !== index;
    buttons[position].setAttribute('aria-pressed', position === index);
  });
  for (const button of document.querySelectorAll('[data-step]')) {
    button.hidden = screenshots[index].length === 1;
  }
  renderScreenshot();
}

function move(step) {
  const count = screenshots[featureIndex].length;
  screenshotIndex = (screenshotIndex + step + count) % count;
  renderScreenshot();
}

buttons.forEach((button, index) => {
  button.onclick = () => {
    if (index !== featureIndex) showFeature(index);
  };
});
select.onchange = () => showFeature(select.selectedIndex);

tablet.onclick = event => {
  if (!dialog.showModal || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  event.preventDefault();
  dialog.showModal();
  renderScreenshot();
};
dialog.querySelector('.close').onclick = () => dialog.close();
dialog.onclick = event => {
  if (event.target === dialog) dialog.close();
};

for (const area of [preview, dialog]) {
  area.querySelectorAll('[data-step]').forEach(button => {
    button.onclick = () => move(Number(button.dataset.step));
  });
  area.onkeydown = event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    move(event.key === 'ArrowLeft' ? -1 : 1);
  };

  const image = area.querySelector('img');
  let start;
  image.ontouchstart = event => { start = event.touches[0]; };
  image.ontouchcancel = () => { start = undefined; };
  image.ontouchend = event => {
    if (!start) return;
    const end = event.changedTouches[0];
    const dx = end.clientX - start.clientX;
    const dy = end.clientY - start.clientY;
    start = undefined;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy)) move(dx < 0 ? 1 : -1);
  };
}

document.querySelectorAll('.screenshot-links').forEach(list => { list.hidden = true; });
showFeature(0);
menu.hidden = picker.hidden = preview.hidden = false;

// Enlarge the pictures of a feature page without leaving it.
// Without this script, or with a modified click, a picture opens as an ordinary link.
const links = [...document.querySelectorAll('main a[href^="screens/"]')];
const viewer = document.createElement('dialog');
viewer.setAttribute('aria-label', 'Screenshot viewer');
viewer.innerHTML = `
  <button type="button" class="close" aria-label="Close screenshot viewer">×</button>
  <div class="stage">
    <button type="button" aria-label="Previous screenshot" data-step="-1">‹</button>
    <img width="1800" height="1350" alt="">
    <button type="button" aria-label="Next screenshot" data-step="1">›</button>
  </div>
  <p class="caption" aria-live="polite"><span class="count"></span> <span class="title"></span></p>`;
document.body.append(viewer);

const image = viewer.querySelector('img');
const steps = viewer.querySelectorAll('[data-step]');
let current = 0;

function show(index) {
  current = (index + links.length) % links.length;
  const title = links[current].getAttribute('aria-label').replace('Enlarge: ', '');
  image.src = links[current].href;
  image.alt = title;
  viewer.querySelector('.title').textContent = title;
  viewer.querySelector('.count').textContent = links.length > 1 ? `${current + 1} of ${links.length}` : '';
}

function move(step) {
  if (links.length > 1) show(current + step);
}

links.forEach((link, index) => {
  link.addEventListener('click', event => {
    if (!viewer.showModal || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    show(index);
    viewer.showModal();
  });
});

steps.forEach(button => {
  button.hidden = links.length < 2;
  button.onclick = () => move(Number(button.dataset.step));
});
viewer.querySelector('.close').onclick = () => viewer.close();
viewer.onclick = event => {
  if (event.target === viewer) viewer.close();
};
viewer.onkeydown = event => {
  if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
  event.preventDefault();
  move(event.key === 'ArrowLeft' ? -1 : 1);
};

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

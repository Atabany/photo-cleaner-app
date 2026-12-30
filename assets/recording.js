/* Matched frames from a single recording. Load the remaining pairs on demand. */
(function () {
  const demo = document.querySelector('[data-compare]');
  if (!demo) return;
  const frame = demo.querySelector('.cut-frame');
  const slider = frame.querySelector('input');
  const status = demo.querySelector('[data-frame-status]');
  const buttons = Array.from(demo.querySelectorAll('[data-frame]'));
  const before = demo.querySelector('.cut-before');
  const after = demo.querySelector('.cut-after');
  const base = new URL('.', before.src);
  const video = frame.querySelector('video');
  const watch = demo.querySelector('[data-watch]');
  const hint = demo.querySelector('[data-hint]');
  const idleHint = hint.textContent;
  let request = 0;

  function showVideo(playing) {
    video.hidden = !playing;
    slider.hidden = playing;
    frame.classList.toggle('watching', playing);
    watch.setAttribute('aria-pressed', String(playing));
    watch.querySelector('span').textContent = playing ? 'Compare' : 'Play 8s';
    hint.textContent = playing ? 'Original recording · 9.4 MB' : idleHint;
    if (!playing) video.pause();
  }
  watch.addEventListener('click', () => {
    if (!video.hidden) return showVideo(false);
    if (!video.src) video.src = new URL('original.mp4', base).href;
    showVideo(true);
    video.play().catch(() => {
      if (video.hidden) return;
      showVideo(false);
      hint.textContent = 'Playback unavailable. Try the frames.';
    });
  });
  video.addEventListener('ended', () => showVideo(false));

  function split() {
    frame.style.setProperty('--split', slider.value + '%');
    slider.setAttribute('aria-valuetext', slider.value + '% original, ' + (100 - slider.value) + '% compressed');
    frame.classList.toggle('only-original', slider.value > 71);
    frame.classList.toggle('only-copy', slider.value < 29);
  }
  slider.addEventListener('input', split);
  split();
  buttons.forEach(button => button.addEventListener('click', async () => {
    if (!video.hidden) showVideo(false);
    const current = ++request;
    const name = button.dataset.frame;
    const label = button.getAttribute('aria-label');
    const pair = ['Album', 'Smaller'].map(suffix => {
      const img = new Image();
      img.src = new URL(name + '-' + suffix + '.webp', base).href;
      return img;
    });
    frame.setAttribute('aria-busy', 'true');
    try {
      await Promise.all(pair.map(img => img.decode()));
      if (request !== current) return;
      before.src = pair[0].src;
      after.src = pair[1].src;
      before.alt = label;
      buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      status.textContent = 'Comparing ' + label + '.';
    } catch {
      if (request === current) status.textContent = 'Could not load that frame. Try again.';
    } finally {
      if (request === current) frame.removeAttribute('aria-busy');
    }
  }));
  demo.classList.add('cut-ready');
})();

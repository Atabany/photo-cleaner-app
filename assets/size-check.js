/* Read only the number of bytes. Never create a URL for the file or copy its contents. */
(function () {
  const check = document.getElementById("size-check");
  if (!check) return;
  const pick = check.querySelector('[type=file]');
  const source = check.querySelector('#source-mb');
  const target = check.querySelector('#target-mb');
  const saved = check.querySelector('output');
  const summary = check.querySelector('[data-summary]');
  const cue = check.querySelector('[data-cue]');
  const bar = check.querySelector('[data-fit]');
  const format = new Intl.NumberFormat('en', {maximumFractionDigits: 6});
  const size = n => format.format(n) + ' MB';
  let exactBytes = null;
  function show() {
    const mb = exactBytes === null ? source.valueAsNumber : exactBytes / 1000000;
    const limit = target.valueAsNumber;
    if (!source.validity.valid || !target.validity.valid || !(mb > 0 && limit > 0)) {
      saved.textContent = 'Enter two sizes';
      summary.textContent = 'Use positive numbers in MB.';
      bar.style.width = '0%';
      return;
    }
    bar.style.width = Math.min(100, limit / mb * 100) + '%';
    if (mb <= limit) {
      saved.textContent = 'It fits';
      summary.textContent = size(mb) + ' is ' + (mb === limit ? 'exactly at' : 'below') + ' your ' + size(limit) + ' limit. Check whether the limit also includes other attachments.';
      return;
    }
    const cut = Math.ceil((mb - limit) * 1000 - 1e-9) / 1000;
    const percent = (mb - limit) / mb * 100;
    const pct = percent < .1 ? 'under 0.1' : percent > 99.9 ? 'over 99.9' : format.format(Math.round(percent * 10) / 10);
    saved.textContent = 'Cut ' + size(cut);
    summary.textContent = 'You need a ' + size(limit) + ' file or smaller. That means reducing the original size by ' + pct + '%. ' +
      (percent > 75 ? 'For a reduction this large, try trimming the clip or sending a link.' : 'Compare the exported size before you send it.');
  }
  function clearFile() {
    pick.value = '';
    exactBytes = null;
    cue.textContent = 'Or enter the file size by hand.';
  }
  source.addEventListener('input', () => {clearFile();show()});
  target.addEventListener('input', show);
  pick.addEventListener('change', () => {
    const file = pick.files[0];
    if (!file) return;
    if (!file.size || (file.type ? !file.type.startsWith('video/') : !/\.(m4v|mov|mp4|webm|mkv|avi)$/i.test(file.name))) {
      clearFile();
      source.value = '';
      cue.textContent = 'Select a nonempty video file or enter its size.';
    } else {
      exactBytes = file.size;
      source.value = String(exactBytes / 1000000);
      cue.textContent = 'Size read locally. No video data was uploaded.';
      pick.value = '';
    }
    show();
  });
  check.querySelector('[data-reset]').addEventListener('click', () => {
    clearFile(); source.value = source.defaultValue; target.value = target.defaultValue; show();
  });
  check.querySelector('[data-interactive]').hidden = false;
  show();
})();

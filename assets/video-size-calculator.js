"use strict";
/* iPhone video size calculator. Local only: no network, nothing stored.
   Figures: Apple's text in Settings > Camera on iOS 27.2 (MB per minute), the same as the tables on the page. */
(function () {
  var DATA = {"formats":[{"id":"hdr","label":"High Efficiency, HDR Video on"},{"id":"he","label":"High Efficiency, HDR Video off"},{"id":"mc","label":"Most Compatible"}],"modes":{"video":{"pick":"4k30","settings":[{"id":"720p30","label":"720p HD at 30 fps","hdr":45,"he":40,"mc":60},{"id":"1080p25","label":"1080p HD at 25 fps (PAL)","hdr":65,"he":60,"mc":130},{"id":"1080p30","label":"1080p HD at 30 fps (default)","hdr":65,"he":60,"mc":130},{"id":"1080p60","label":"1080p HD at 60 fps","hdr":100,"he":90,"mc":175},{"id":"1080p120","label":"1080p HD at 120 fps","hdr":190,"he":170,"mc":340},{"id":"4k24","label":"4K at 24 fps","hdr":150,"he":135,"mc":270},{"id":"4k25","label":"4K at 25 fps (PAL)","hdr":190,"he":170,"mc":270},{"id":"4k30","label":"4K at 30 fps","hdr":190,"he":170,"mc":350},{"id":"4k60","label":"4K at 60 fps","hdr":440,"he":400,"mc":null},{"id":"4k100","label":"4K at 100 fps (PAL)","hdr":700,"he":630,"mc":null},{"id":"4k120","label":"4K at 120 fps","hdr":800,"he":740,"mc":null}]},"slomo":{"pick":"s1080p240","labels":{"hdr":"High Efficiency with HDR","he":"High Efficiency"},"settings":[{"id":"s720p120","label":"720p HD at 120 fps","hdr":null,"he":null,"mc":230},{"id":"s720p240","label":"720p HD at 240 fps","hdr":null,"he":170,"mc":300},{"id":"s1080p120","label":"1080p HD at 120 fps","hdr":null,"he":170,"mc":350},{"id":"s1080p240","label":"1080p HD at 240 fps","hdr":null,"he":480,"mc":null},{"id":"s4k100","label":"4K at 100 fps (PAL)","hdr":700,"he":630,"mc":null},{"id":"s4k120","label":"4K at 120 fps","hdr":800,"he":740,"mc":null}]},"prores":{"pick":"pr4k30","settings":[{"id":"pr1080p30","label":"ProRes 1080p at 30 fps","prores":1700},{"id":"pr4k30","label":"ProRes 4K at 30 fps","prores":6000}]}}};
  var $ = function (id) { return document.getElementById(id); };
  var mode = $("vs-mode"), setting = $("vs-setting"), format = $("vs-format"), minutes = $("vs-minutes"), free = $("vs-free");
  var sizeOut = $("vs-size"), sizeNote = $("vs-size-note"), fitOut = $("vs-fit"), fitNote = $("vs-fit-note");
  if (!mode || !setting || !format || !minutes || !free || !sizeOut || !fitOut) return;

  function num(x, digits) {
    return x.toLocaleString("en-US", { maximumFractionDigits: digits === undefined ? 2 : digits });
  }
  function size(mb) {
    if (mb < 1000) return num(mb, 1) + " MB";
    return num(mb / 1000, 2) + " GB";
  }
  function dur(m) {
    if (m < 60) return m + " min";
    return Math.floor(m / 60) + " h" + (m % 60 ? " " + (m % 60) + " min" : "");
  }
  function read(input) {
    var v = parseFloat(String(input.value).replace(",", "."));
    return isFinite(v) && v >= 0 ? v : NaN;
  }
  function current() {
    var list = DATA.modes[mode.value].settings;
    for (var i = 0; i < list.length; i++) if (list[i].id === setting.value) return list[i];
    return list[0];
  }
  function fillSettings() {
    var m = DATA.modes[mode.value];
    setting.textContent = "";
    m.settings.forEach(function (s) {
      var o = document.createElement("option");
      o.value = s.id; o.textContent = s.label; o.selected = s.id === m.pick;
      setting.appendChild(o);
    });
  }
  function fillFormats() {
    var s = current(), keep = format.value, first = null, labels = DATA.modes[mode.value].labels || {};
    format.textContent = "";
    if (s.prores) {
      var p = document.createElement("option");
      p.value = "prores"; p.textContent = "ProRes (10-bit HDR)";
      format.appendChild(p); format.disabled = true;
      return;
    }
    format.disabled = false;
    DATA.formats.forEach(function (f) {
      var o = document.createElement("option"), ok = typeof s[f.id] === "number";
      o.value = f.id; o.disabled = !ok;
      o.textContent = (labels[f.id] || f.label) + (ok ? "" : " (not offered)");
      if (ok && first === null) first = f.id;
      format.appendChild(o);
    });
    format.value = typeof s[keep] === "number" ? keep : first;
  }
  function rate() {
    var s = current();
    return s.prores ? s.prores : s[format.value];
  }
  function update() {
    var r = rate(), mins = read(minutes), gb = read(free);
    if (typeof r !== "number") { fillFormats(); r = rate(); }
    if (typeof r !== "number") return;
    if (isNaN(mins)) {
      sizeOut.textContent = "n/a"; sizeNote.textContent = "Enter the minutes recorded.";
    } else {
      sizeOut.textContent = size(mins * r);
      sizeNote.textContent = num(mins) + (mins === 1 ? " minute" : " minutes") + " at about " + size(r) + " a minute.";
    }
    if (isNaN(gb)) {
      fitOut.textContent = "n/a"; fitNote.textContent = "Enter your free space in GB.";
    } else {
      var fits = Math.floor(gb * 1000 / r);
      fitOut.textContent = dur(fits);
      fitNote.textContent = "About " + num(fits, 0) + (fits === 1 ? " minute" : " minutes") + " of this setting in " + num(gb) + " GB.";
    }
  }
  mode.addEventListener("change", function () { fillSettings(); fillFormats(); update(); });
  setting.addEventListener("change", function () { fillFormats(); update(); });
  format.addEventListener("change", update);
  minutes.addEventListener("input", update);
  free.addEventListener("input", update);
  $("vs-form").addEventListener("submit", function (e) { e.preventDefault(); update(); });
  fillFormats();
  update();
})();

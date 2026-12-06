(function () {
  "use strict";
  var form = document.getElementById("sim-form");
  if (!form) return;

  var elPhotos = document.getElementById("sim-photos");
  var elDupPct = document.getElementById("sim-dup");
  var elShots = document.getElementById("sim-shots");
  var elVideos = document.getElementById("sim-videos");
  var elDupOut = document.getElementById("sim-dup-val");

  var outGb = document.getElementById("sim-gb");
  var outCount = document.getElementById("sim-count");
  var outTime = document.getElementById("sim-time");
  var outNote = document.getElementById("sim-note");

  function num(el, fallback) {
    var v = parseFloat(el && el.value);
    return isFinite(v) && v >= 0 ? v : fallback;
  }

  function fmtGb(mb) {
    if (mb < 1000) return Math.round(mb).toLocaleString("en-US") + " MB";
    var gb = mb / 1000;
    return (gb < 10 ? gb.toFixed(1) : Math.round(gb).toLocaleString("en-US")) + " GB";
  }

  function fmtMins(mins) {
    if (mins < 60) return Math.max(1, Math.round(mins)) + " min";
    var h = Math.floor(mins / 60);
    var m = Math.round(mins % 60);
    return m ? h + "h " + m + "m" : h + "h";
  }

  function update() {
    var photos = Math.min(500000, num(elPhotos, 10000));
    var dupPct = Math.min(60, num(elDupPct, 18));
    var shots = Math.min(100000, num(elShots, 800));
    var vidMins = Math.min(10000, num(elVideos, 45));

    if (elDupOut) elDupOut.textContent = dupPct + "%";

    // Conservative decimal estimates aligned with Apple Settings -> Camera (24 MP HEIF ~3 MB, screenshot ~1.2 MB, 4K 30fps ~190 MB/min)
    var dupPhotos = Math.round(photos * (dupPct / 100));
    var dupMb = dupPhotos * 3.0;
    var shotMb = shots * 1.2;
    var vidMb = vidMins * 190.0;
    var totalMb = dupMb + shotMb + vidMb;
    var removableItems = dupPhotos + shots + Math.round(vidMins / 1.5);

    // Manual grid selection ~3.5s/item vs swipe + smart grouping ~0.9s/item
    var manualMins = (removableItems * 3.5) / 60;
    var swipeMins = (removableItems * 0.9) / 60;

    if (outGb) outGb.textContent = fmtGb(totalMb);
    if (outCount) outCount.textContent = removableItems.toLocaleString("en-US") + " items";
    if (outTime) outTime.textContent = fmtMins(swipeMins) + " vs " + fmtMins(manualMins) + " manual";
    if (outNote) {
      outNote.textContent =
        "Breakdown: ~" + fmtGb(dupMb) + " from " + dupPhotos.toLocaleString("en-US") +
        " duplicate/similar photos, ~" + fmtGb(shotMb) + " from screenshots, and ~" +
        fmtGb(vidMb) + " from " + Math.round(vidMins) + " min of 4K video.";
    }
  }

  form.addEventListener("input", update);
  form.addEventListener("change", update);
  update();
})();

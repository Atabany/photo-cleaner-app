"use strict";
/* iPhone photo capacity calculator. Local only: no network, nothing stored.
   Figures: Apple's per-photo sizes in Settings > Camera on iOS 27.2 (MB) and the 12GB to 24GB its iPhone
   specifications give for a standard configuration, the same as the tables on the page. */
(function () {
  var DATA = {"low":12,"high":24,"caps":{"64":"64 GB","128":"128 GB","256":"256 GB","512":"512 GB","1000":"1 TB","2000":"2 TB"},"photo":{"heif12":2,"heif24":3,"heif48":5,"jpeg12":3,"jpeg24":4.8,"raw12":25,"raw24":35,"raw48":75,"rawxl12":18,"rawxl48":46,"rawxy12":11,"rawxy48":20}};
  var $ = function (id) { return document.getElementById(id); };
  var capacity = $("pc-capacity"), format = $("pc-format"), other = $("pc-other"), out = $("pc-count"), note = $("pc-note");
  if (!capacity || !format || !other || !out || !note) return;

  function num(x) { return x.toLocaleString("en-US", { maximumFractionDigits: 2 }); }
  function photos(usableGb, mb) {
    if (usableGb <= 0) return 0;
    var raw = Math.floor(usableGb * 1000 / mb + 1e-9);
    return raw >= 1000 ? Math.floor(raw / 100) * 100 : Math.floor(raw / 10) * 10;
  }
  function update() {
    var cap = Number(capacity.value), mb = DATA.photo[format.value];
    var used = parseFloat(String(other.value).replace(",", "."));
    if (other.value === "") used = 0;
    if (!isFinite(used) || used < 0) { out.textContent = "n/a"; note.textContent = "Enter the space your other data uses, in GB."; return; }
    var lo = photos(cap - DATA.high - used, mb), hi = photos(cap - DATA.low - used, mb);
    var label = DATA.caps[String(cap)];
    var rest = ", less the " + DATA.low + " to " + DATA.high + " GB Apple says iOS and its apps use" +
      (used > 0 ? " and " + num(used) + " GB of your own data" : "") + ", at about " + num(mb) + " MB a photo.";
    if (hi <= 0) {
      out.textContent = "No room left";
      note.textContent = label + rest + " The other data already fills this iPhone.";
    } else if (lo <= 0) {
      out.textContent = "Up to " + num(hi) + " photos";
      note.textContent = label + rest;
    } else {
      out.textContent = num(lo) + " to " + num(hi) + " photos";
      note.textContent = label + rest;
    }
  }
  capacity.addEventListener("change", update);
  format.addEventListener("change", update);
  other.addEventListener("input", update);
  $("pc-form").addEventListener("submit", function (e) { e.preventDefault(); update(); });
  update();
})();

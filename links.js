// LinkedIn/Instagram URLs are not in the HTML as plain text (against simple scrapers).
// Each link carries data-l = base64 of the reversed URL; it is decoded on first interaction.
(function () {
  function reveal(a) {
    if (a.dataset.l) {
      a.href = atob(a.dataset.l).split("").reverse().join("");
      delete a.dataset.l;
    }
  }
  document.querySelectorAll("a[data-l]").forEach(function (a) {
    ["mouseenter", "focus", "touchstart"].forEach(function (ev) {
      a.addEventListener(ev, function () { reveal(a); }, { passive: true });
    });
    a.addEventListener("click", function () { reveal(a); });
  });
})();

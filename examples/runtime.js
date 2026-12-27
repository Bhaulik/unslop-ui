(function () {
  const params = new URLSearchParams(location.search);
  const state = params.get("state") || "before";
  const play = params.get("play") === "1";
  const chrome = params.get("chrome") === "0" ? "0" : "1";
  document.body.dataset.state = play ? "before" : state;
  document.body.dataset.play = play ? "1" : "0";
  document.body.dataset.chrome = chrome;

  const after = document.querySelector(".pane.after");
  const wipe = document.querySelector(".wipe");
  const caption = document.querySelector(".caption");

  function setProgress(t) {
    const p = Math.max(0, Math.min(1, t));
    after.style.clipPath = `inset(0 0 0 ${(1 - p) * 100}%)`;
    if (wipe) wipe.style.left = `${p * 100}%`;
    if (caption) caption.textContent = p < 0.5 ? "Before" : "After";
    document.body.dataset.state = p >= 1 ? "after" : p <= 0 ? "before" : "wipe";
  }

  if (!play) {
    setProgress(state === "after" ? 1 : 0);
    return;
  }

  const holdBefore = 700;
  const wipeMs = 1400;
  const holdAfter = 900;
  const start = performance.now();

  function frame(now) {
    const t = now - start;
    if (t < holdBefore) {
      setProgress(0);
    } else if (t < holdBefore + wipeMs) {
      const u = (t - holdBefore) / wipeMs;
      const eased = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
      setProgress(eased);
    } else {
      setProgress(1);
    }
    if (t < holdBefore + wipeMs + holdAfter) requestAnimationFrame(frame);
  }

  requestAnimationFrame(frame);
  window.__unslopDuration = holdBefore + wipeMs + holdAfter;
})();

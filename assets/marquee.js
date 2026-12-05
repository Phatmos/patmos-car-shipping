(() => {
  function initialize() {
    const section = document.querySelector('.patmos-brands');
    if (!section) return false;
    for (const row of section.querySelectorAll('.pt-marq, .pt-marqr')) {
      let frame;
      function ramp(target) {
        cancelAnimationFrame(frame);
        const animation = row.getAnimations()[0];
        if (!animation) return;
        const startRate = animation.playbackRate;
        let started;
        function tick(now) {
          started ??= now;
          const elapsed = Math.min(1, (now - started) / 380);
          animation.updatePlaybackRate(startRate + (target - startRate) * elapsed);
          if (elapsed < 1) frame = requestAnimationFrame(tick);
        }
        frame = requestAnimationFrame(tick);
      }
      row.addEventListener('pointerenter', () => ramp(.42));
      row.addEventListener('pointerleave', () => ramp(1));
    }
    return true;
  }
  if (!initialize()) {
    const observer = new MutationObserver(() => {
      if (initialize()) observer.disconnect();
    });
    observer.observe(document.body, {childList: true, subtree: true});
  }
})();

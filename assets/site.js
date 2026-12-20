(() => {
  "use strict";
  const menu = document.querySelector(".mobile-nav");
  if (menu) {
    menu.addEventListener("click", e => { if (e.target.closest("a")) menu.open = false; });
    document.addEventListener("keydown", e => { if (e.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); } });
    document.addEventListener("click", e => { if (menu.open && !menu.contains(e.target)) menu.open = false; });
  }
  const links = [...document.querySelectorAll(".toc nav a[href^='#']")];
  if (!links.length) return;
  const targets = links.map(link => document.getElementById(decodeURIComponent(link.hash.slice(1)))).filter(Boolean);
  if (!targets.length) return;
  let scheduled = false;
  function update() {
    scheduled = false;
    const header = document.querySelector(".site-header");
    const threshold = (header?.getBoundingClientRect().height || 76) + 40;
    let active = null;
    for (const target of targets) { if (target.getBoundingClientRect().top <= threshold) active = target.id; else break; }
    if (!active && location.hash) active = decodeURIComponent(location.hash.slice(1));
    for (const link of links) {
      if (active && decodeURIComponent(link.hash.slice(1)) === active) link.setAttribute("aria-current","location");
      else link.removeAttribute("aria-current");
    }
  }
  function schedule() { if (!scheduled) { scheduled = true; requestAnimationFrame(update); } }
  window.addEventListener("scroll", schedule, { passive: true });
  window.addEventListener("resize", schedule);
  window.addEventListener("hashchange", schedule);
  update();
})();

(() => {
  "use strict";
  const controls = document.getElementById("directory-controls");
  const grid = document.getElementById("project-grid");
  if (!controls || !grid) return;
  const cards = [...grid.querySelectorAll(".project-card")];
  const search = document.getElementById("project-search"), sort = document.getElementById("project-sort");
  const filters = [...controls.querySelectorAll("[data-filter]")];
  const status = document.getElementById("filter-status"), empty = document.getElementById("empty-state");
  const reset = document.getElementById("reset-filters"), clear = document.getElementById("clear-search");
  const emptyReset = document.getElementById("empty-reset");
  let category = "all";
  const norm = value => value.normalize("NFKD").toLowerCase().replace(/[\u0300-\u036f]/g, "").replace(/[–—-]/g," ").trim();
  const searchable = new Map(cards.map(card => [card,norm(card.dataset.search || card.textContent)]));
  function loadURL() {
    const params = new URLSearchParams(location.search);
    const selected = params.get("category");
    category = filters.some(b => b.dataset.filter === selected) ? selected : "all";
    search.value = (params.get("q") || "").slice(0,200);
    sort.value = params.get("sort") === "title" ? "title" : "featured";
  }
  function apply(writeURL = true) {
    const query = norm(search.value);
    const tokens = query.split(/\s+/).filter(Boolean);
    let count = 0;
    const ordered = sort.value === "title" ? [...cards].sort((a,b) => a.querySelector("h3").textContent.localeCompare(b.querySelector("h3").textContent)) : cards;
    for (const card of ordered) {
      grid.append(card);
      const show = (category === "all" || card.dataset.category === category) && tokens.every(token => searchable.get(card).includes(token));
      card.hidden = !show;
      if (show) count++;
    }
    filters.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.filter === category)));
    status.textContent = `Showing ${count} of ${cards.length} project${cards.length === 1 ? "" : "s"}`;
    clear.hidden = !search.value; reset.hidden = !query && category === "all" && sort.value === "featured";
    empty.hidden = count > 0;
    if (writeURL) {
      const params = new URLSearchParams(location.search);
      if (category !== "all") params.set("category",category); else params.delete("category");
      if (search.value.trim()) params.set("q",search.value.trim()); else params.delete("q");
      if (sort.value === "title") params.set("sort","title"); else params.delete("sort");
      history.replaceState(null,"",location.pathname + (params.size ? "?" + params.toString() : "") + location.hash);
    }
  }
  function resetAll() { category="all";search.value="";sort.value="featured";apply();search.focus(); }
  controls.hidden = false;
  loadURL(); apply(false);
  search.addEventListener("input",() => apply());
  search.addEventListener("keydown", e => { if (e.key === "Escape") { search.value="";apply(); } });
  sort.addEventListener("change",()=>apply());
  filters.forEach(btn => btn.addEventListener("click", () => { category=btn.dataset.filter;apply(); }));
  clear.addEventListener("click",() => { search.value="";apply();search.focus(); });
  reset.addEventListener("click",resetAll); emptyReset.addEventListener("click",resetAll);
  window.addEventListener("popstate",() => { loadURL();apply(false); });
})();

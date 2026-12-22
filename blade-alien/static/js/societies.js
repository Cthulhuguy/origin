/* Shared Society / Group detail panel for Story Generators. */
(function () {
  function catalog() {
    if (window.__SOCIETIES_BY_ID) return window.__SOCIETIES_BY_ID;
    var el = document.getElementById("societies-catalog-data");
    if (!el) return {};
    try {
      var data = JSON.parse(el.textContent || "{}");
      window.__SOCIETIES_BY_ID = data.by_id || {};
      return window.__SOCIETIES_BY_ID;
    } catch (e) {
      return {};
    }
  }

  function updateDetail(sel) {
    var root = sel.closest("[data-societies-root]") || sel.parentElement;
    var panel = root ? root.querySelector("[data-society-detail]") : null;
    if (!panel) return;
    var id = sel.value;
    var byId = catalog();
    if (!id || id === "__NONE__" || id === "__RANDOM__" || !byId[id]) {
      panel.hidden = true;
      panel.textContent = "";
      return;
    }
    var row = byId[id];
    var head = row.name + (row.group ? " — " + row.group : "");
    panel.textContent = head + "\n\n" + (row.summary || "");
    panel.hidden = false;
  }

  function wire(sel) {
    if (sel.dataset.societyWired === "1") return;
    sel.dataset.societyWired = "1";
    sel.addEventListener("change", function () {
      updateDetail(sel);
    });
    updateDetail(sel);
  }

  function wireAll() {
    document.querySelectorAll("[data-society-select]").forEach(wire);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", wireAll);
  } else {
    wireAll();
  }
  window.tableLedgerWireSocieties = wireAll;
})();

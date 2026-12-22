/**
 * Per-section "Random all" for multi-slot None/Random dropdowns (all games).
 *
 * 1) Numbered selects sharing a name prefix (foo_1, foo_2, …) that offer both
 *    __NONE__ and __RANDOM__ get a toolbar above their common parent.
 * 2) Containers marked [data-slot-section] with 2+ such selects also get one.
 */
(function () {
  "use strict";

  var RANDOM = "__RANDOM__";
  var NONE = "__NONE__";
  var TOOLBAR_CLASS = "slot-section-toolbar";

  function hasOption(sel, value) {
    if (!sel || !sel.options) return false;
    for (var i = 0; i < sel.options.length; i++) {
      if (sel.options[i].value === value) return true;
    }
    return false;
  }

  function isSlotSelect(sel) {
    return (
      sel &&
      sel.tagName === "SELECT" &&
      hasOption(sel, NONE) &&
      hasOption(sel, RANDOM)
    );
  }

  function setSelectValue(sel, value) {
    if (!sel || !hasOption(sel, value)) return false;
    if (sel.value === value) {
      sel.dispatchEvent(new Event("change", { bubbles: true }));
      return true;
    }
    sel.value = value;
    sel.dispatchEvent(new Event("change", { bubbles: true }));
    return true;
  }

  function applyToSelects(selects, value) {
    var n = 0;
    for (var i = 0; i < selects.length; i++) {
      if (setSelectValue(selects[i], value)) n++;
    }
    return n;
  }

  function commonAncestor(nodes) {
    if (!nodes || !nodes.length) return null;
    var ancestor = nodes[0];
    while (ancestor) {
      var ok = true;
      for (var i = 1; i < nodes.length; i++) {
        if (!ancestor.contains(nodes[i])) {
          ok = false;
          break;
        }
      }
      if (ok) {
        // Prefer the tightest parent that is not a label wrapping a single select.
        if (ancestor.tagName === "LABEL" && nodes.length > 1) {
          ancestor = ancestor.parentElement;
          continue;
        }
        return ancestor;
      }
      ancestor = ancestor.parentElement;
    }
    return null;
  }

  function collectLiveSelects(host, nameFilter) {
    var out = [];
    var sels = host.querySelectorAll("select");
    for (var i = 0; i < sels.length; i++) {
      var sel = sels[i];
      if (!isSlotSelect(sel)) continue;
      if (nameFilter) {
        var n = String(sel.name || "");
        if (nameFilter.mode === "prefix") {
          if (n.indexOf(nameFilter.value) !== 0) continue;
        } else if (nameFilter.mode === "exact") {
          if (n !== nameFilter.value) continue;
        }
      }
      out.push(sel);
    }
    return out;
  }

  function makeToolbar(host, nameFilter) {
    var bar = document.createElement("div");
    bar.className = TOOLBAR_CLASS;
    bar.setAttribute("data-slot-toolbar", "1");
    bar.style.cssText =
      "display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:0 0 10px;";

    function btn(label, value, title) {
      var b = document.createElement("button");
      b.type = "button";
      b.textContent = label;
      b.title = title;
      b.setAttribute("data-slot-fill", value);
      b.style.cssText =
        "cursor:pointer;font-size:12px;font-weight:bold;padding:5px 10px;" +
        "border:1px solid currentColor;background:transparent;color:inherit;" +
        "border-radius:4px;opacity:0.92;";
      b.addEventListener("click", function (ev) {
        ev.preventDefault();
        // Re-query so dynamically added slots (Torque Borg +Add, etc.) are included.
        applyToSelects(collectLiveSelects(host, nameFilter), value);
      });
      return b;
    }

    bar.appendChild(
      btn(
        "🎲 Random all",
        RANDOM,
        "Set every dropdown in this section to Random"
      )
    );
    bar.appendChild(
      btn(
        "— None all",
        NONE,
        "Clear every dropdown in this section back to None"
      )
    );
    return bar;
  }

  function injectToolbar(host, selects, nameFilter) {
    if (!host || !selects || selects.length < 2) return;
    if (host.querySelector(":scope > [data-slot-toolbar]")) return;
    // Avoid stacking if an ancestor already toolbars the exact same select set.
    var existing = host.querySelector("[data-slot-toolbar]");
    var names = selects
      .map(function (s) {
        return s.name || s.id || "";
      })
      .filter(Boolean)
      .sort()
      .join("|");
    if (existing) {
      var marked = existing.getAttribute("data-slot-names") || "";
      if (marked === names) return;
    }
    var bar = makeToolbar(host, nameFilter || null);
    bar.setAttribute("data-slot-names", names);
    host.insertBefore(bar, host.firstChild);
  }

  function groupNumberedSelects(root) {
    var groups = {};
    var selects = root.querySelectorAll("select[name]");
    for (var i = 0; i < selects.length; i++) {
      var sel = selects[i];
      if (!isSlotSelect(sel)) continue;
      var m = String(sel.name).match(/^(.*_)(\d+)$/);
      if (!m) continue;
      var key = m[1];
      if (!groups[key]) groups[key] = [];
      groups[key].push(sel);
    }
    Object.keys(groups).forEach(function (key) {
      var list = groups[key];
      if (list.length < 2) return;
      // Sort by index so toolbar order matches UI.
      list.sort(function (a, b) {
        var ai = parseInt(String(a.name).replace(/^.*_/, ""), 10) || 0;
        var bi = parseInt(String(b.name).replace(/^.*_/, ""), 10) || 0;
        return ai - bi;
      });
      var host = commonAncestor(list);
      if (!host) return;
      // Explicit [data-slot-section] ancestors own the toolbar for their selects.
      if (host.closest && host.closest("[data-slot-section]")) return;
      // Prefer the tightest grid/div that contains every select in the group.
      var grid = null;
      for (var j = 0; j < list.length; j++) {
        var p = list[j].closest("div");
        if (p && list.every(function (s) { return p.contains(s); })) {
          grid = p;
          break;
        }
      }
      injectToolbar(grid || host, list, { mode: "prefix", value: key });
    });
  }

  function groupSameNameSelects(root) {
    // e.g. Mörk Borg Villains / Torque Borg foes: multiple selects named "villain"
    var groups = {};
    var selects = root.querySelectorAll("select[name]");
    for (var i = 0; i < selects.length; i++) {
      var sel = selects[i];
      if (!isSlotSelect(sel)) continue;
      var name = String(sel.name || "");
      if (!name || /_\d+$/.test(name)) continue;
      if (!groups[name]) groups[name] = [];
      groups[name].push(sel);
    }
    Object.keys(groups).forEach(function (key) {
      var list = groups[key];
      if (list.length < 2) return;
      var host = commonAncestor(list);
      if (!host) return;
      if (host.closest && host.closest("[data-slot-section]")) return;
      var grid = null;
      for (var j = 0; j < list.length; j++) {
        var p = list[j].closest("div");
        if (p && list.every(function (s) { return p.contains(s); })) {
          grid = p;
          break;
        }
      }
      injectToolbar(grid || host, list, { mode: "exact", value: key });
    });
  }

  function enhanceExplicitSections(root) {
    var sections = root.querySelectorAll("[data-slot-section]");
    for (var i = 0; i < sections.length; i++) {
      var section = sections[i];
      var list = [];
      var sels = section.querySelectorAll("select");
      for (var j = 0; j < sels.length; j++) {
        if (isSlotSelect(sels[j])) list.push(sels[j]);
      }
      if (list.length < 2) continue;
      injectToolbar(section, list, null);
    }
  }

  function enhance(root) {
    root = root || document;
    // Scope auto-grouping per generator/form so Twilight beasts don't merge with Mörk Borg beasts.
    var scopes = root.querySelectorAll
      ? root.querySelectorAll(".game-generator, form")
      : [];
    if (scopes && scopes.length) {
      for (var i = 0; i < scopes.length; i++) {
        groupNumberedSelects(scopes[i]);
        groupSameNameSelects(scopes[i]);
      }
    } else {
      groupNumberedSelects(root);
      groupSameNameSelects(root);
    }
    enhanceExplicitSections(root);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () {
      enhance(document);
    });
  } else {
    enhance(document);
  }

  // Re-run when game generator panels are shown (stories page toggles).
  document.addEventListener(
    "change",
    function (ev) {
      var t = ev.target;
      if (!t || !t.id) return;
      if (
        t.id === "game-filter" ||
        t.name === "game" ||
        (t.tagName === "SELECT" && /game/i.test(t.id || ""))
      ) {
        setTimeout(function () {
          enhance(document);
        }, 50);
      }
    },
    true
  );

  window.TableLedgerSlotSections = { enhance: enhance, applyToSelects: applyToSelects };
})();

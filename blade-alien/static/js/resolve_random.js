/**
 * App-wide: when a <select> is set to __RANDOM__, immediately lock a concrete
 * option from that same dropdown (excluding None / Random / empty sentinels).
 *
 * Also resolves any leftover __RANDOM__ values on form submit so generators
 * always receive a real pick when one was available in the menu.
 */
(function () {
  "use strict";

  var KEEP_RANDOM_PREFIXES = ["__RANDOM_QP", "__RANDOM_EP"];

  function isKeepRandom(val) {
    var v = String(val || "").trim();
    for (var i = 0; i < KEEP_RANDOM_PREFIXES.length; i++) {
      if (v.indexOf(KEEP_RANDOM_PREFIXES[i]) === 0 && v !== "__RANDOM__") {
        return true;
      }
    }
    return false;
  }

  function isRandomValue(val) {
    var v = String(val || "").trim();
    if (!v || isKeepRandom(v)) return false;
    if (v === "__RANDOM__" || v === "Random" || v === "random") return true;
    // Allow __RANDOM__ with suffixes only when exact match above; generic Random stays.
    return false;
  }

  function isSentinelValue(val) {
    var v = String(val || "").trim();
    if (!v) return true;
    if (
      v === "__NONE__" ||
      v === "None" ||
      v === "none" ||
      v === "__NEW__" ||
      v === "__CUSTOM__"
    ) {
      return true;
    }
    if (isRandomValue(v) || isKeepRandom(v)) return true;
    return false;
  }

  function concreteOptions(sel) {
    var out = [];
    if (!sel || !sel.options) return out;
    for (var i = 0; i < sel.options.length; i++) {
      var opt = sel.options[i];
      if (!opt || opt.disabled) continue;
      if (isSentinelValue(opt.value)) continue;
      out.push(opt);
    }
    return out;
  }

  function resolveSelect(sel) {
    if (!sel || sel.tagName !== "SELECT") return false;
    if (sel.disabled) return false;
    if (sel.getAttribute("data-keep-random") === "1") return false;
    if (!isRandomValue(sel.value)) return false;
    var pool = concreteOptions(sel);
    if (!pool.length) return false;
    var pick = pool[Math.floor(Math.random() * pool.length)];
    if (!pick) return false;
    sel._tlResolvingRandom = true;
    try {
      sel.value = pick.value;
      // Re-fire change so dependent menus (theme → assignment, etc.) refresh.
      sel.dispatchEvent(new Event("change", { bubbles: true }));
    } finally {
      sel._tlResolvingRandom = false;
    }
    return true;
  }

  function resolveAll(root) {
    root = root || document;
    var n = 0;
    var sels = root.querySelectorAll ? root.querySelectorAll("select") : [];
    for (var i = 0; i < sels.length; i++) {
      if (resolveSelect(sels[i])) n++;
    }
    return n;
  }

  function pickRandomInto(sel) {
    if (!sel || sel.tagName !== "SELECT" || sel.disabled) return false;
    if (!concreteOptions(sel).length) {
      // No concrete rows yet — leave/set Random so the server can still roll.
      if (hasOption(sel, "__RANDOM__")) {
        sel.value = "__RANDOM__";
        sel.dispatchEvent(new Event("change", { bubbles: true }));
      }
      return false;
    }
    sel.value = "__RANDOM__";
    return resolveSelect(sel);
  }

  function hasOption(sel, value) {
    if (!sel || !sel.options) return false;
    for (var i = 0; i < sel.options.length; i++) {
      if (sel.options[i].value === value) return true;
    }
    return false;
  }

  document.addEventListener(
    "change",
    function (ev) {
      var t = ev.target;
      if (!t || t.tagName !== "SELECT") return;
      if (t._tlResolvingRandom) return;
      resolveSelect(t);
    },
    true
  );

  document.addEventListener(
    "submit",
    function (ev) {
      var form = ev.target;
      if (!form || form.tagName !== "FORM") return;
      resolveAll(form);
    },
    true
  );

  // Stories / Characters Generate buttons are type=button and build FormData
  // themselves — they never fire submit. Resolve Random in capture phase so
  // the serialized body matches the locked picks that land in the GM prompt.
  document.addEventListener(
    "click",
    function (ev) {
      var t = ev.target;
      if (!t) return;
      if (t.closest) {
        var btn = t.closest("button");
        if (btn) t = btn;
      }
      if (!t || String(t.tagName || "").toUpperCase() !== "BUTTON") return;
      var label = String(t.textContent || t.value || "").toLowerCase();
      var id = String(t.id || "").toLowerCase();
      var looksGenerate =
        id.indexOf("generate") !== -1 ||
        (label.indexOf("generate") !== -1 &&
          (label.indexOf("prompt") !== -1 ||
            label.indexOf("story") !== -1 ||
            label.indexOf("mission") !== -1 ||
            label.indexOf("adventure") !== -1 ||
            label.indexOf("briefing") !== -1 ||
            label.indexOf("hunt") !== -1 ||
            label.indexOf("case") !== -1 ||
            label.indexOf("tale") !== -1 ||
            label.indexOf("gemini") !== -1 ||
            label.indexOf("claude") !== -1 ||
            label.indexOf("character") !== -1));
      if (!looksGenerate) return;
      var form = t.form || (t.closest && t.closest("form"));
      if (!form) return;
      resolveAll(form);
    },
    true
  );

  // After dynamic option lists rebuild (theme → assignment, nature → hooks),
  // resolve a leftover Random if concrete rows just appeared.
  var _moScheduled = false;
  function scheduleScan() {
    if (_moScheduled) return;
    _moScheduled = true;
    setTimeout(function () {
      _moScheduled = false;
      resolveAll(document);
    }, 0);
  }
  if (typeof MutationObserver !== "undefined") {
    try {
      var mo = new MutationObserver(function (mutations) {
        for (var i = 0; i < mutations.length; i++) {
          var m = mutations[i];
          if (m.type === "childList" && m.target && m.target.tagName === "SELECT") {
            scheduleScan();
            return;
          }
        }
      });
      if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", function () {
          mo.observe(document.documentElement, { childList: true, subtree: true });
        });
      } else {
        mo.observe(document.documentElement, { childList: true, subtree: true });
      }
    } catch (e) {
      /* ignore */
    }
  }

  window.TableLedgerResolveRandom = {
    resolveSelect: resolveSelect,
    resolveAll: resolveAll,
    pickRandomInto: pickRandomInto,
    concreteOptions: concreteOptions,
    isRandomValue: isRandomValue,
  };
})();

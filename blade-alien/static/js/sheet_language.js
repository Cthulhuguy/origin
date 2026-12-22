/**
 * Legacy shim — app-wide language lives in app_language.js.
 * Kept so older cached pages that still load this file do not break.
 */
(function () {
    if (window.TableLedgerAppLanguage) {
        window.TableLedgerSheetLanguage = {
            applySheetLanguage: window.TableLedgerAppLanguage.applyLanguage,
            ensureGenerateLanguageControls: function () {},
            normalize: window.TableLedgerAppLanguage.normalize,
        };
        return;
    }
    const STORAGE_KEY = "tableLedger.sheetLanguageDefault";

    const ES = {
        "Character Sheet:": "Hoja de personaje:",
        "Print to PDF": "Imprimir a PDF",
        "← Back to Roster": "← Volver a la lista",
        "&larr; Back to Roster": "← Volver a la lista",
        "Back to Roster": "Volver a la lista",
        "Identity & Info": "Identidad e información",
        "Profile picture (PNG or JPEG)": "Foto de perfil (PNG o JPEG)",
        "Profile picture (PNG or JPEG, optional):": "Foto de perfil (PNG o JPEG, opcional):",
        "No picture": "Sin foto",
        "Remove picture": "Quitar foto",
        "Name:": "Nombre:",
        "Name": "Nombre",
        "Name me (d6×d8)": "Nómbrame (d6×d8)",
        "Copy into Name": "Copiar al Nombre",
        "Game System:": "Sistema de juego:",
        "Game:": "Juego:",
        "Type:": "Tipo:",
        "Career / Role:": "Carrera / Rol:",
        "Career:": "Carrera:",
        "New note": "Nota nueva",
        "Notes": "Notas",
        "Brief Notes (Optional):": "Notas breves (opcional):",
        "Add Character": "Añadir personaje",
        "Generate character": "Generar personaje",
        "Character Roster": "Lista de personajes",
        "Add New Character": "Añadir personaje nuevo",
        "Filter:": "Filtro:",
        "All": "Todos",
        "PCs": "PJs",
        "NPCs": "PNJs",
        "Health, Wounds & Stability": "Salud, heridas y estabilidad",
        "Wounds summary:": "Resumen de heridas:",
        "Stability summary:": "Resumen de estabilidad:",
        "Appearance:": "Apariencia:",
        "Dark Secrets:": "Secretos oscuros:",
        "Disadvantages:": "Desventajas:",
        "Advantages:": "Ventajas:",
        "Dramatic Hooks & Relations:": "Ganchos dramáticos y relaciones:",
        "Kin:": "Linaje:",
        "Profession:": "Profesión:",
        "Age:": "Edad:",
        "Weakness:": "Debilidad:",
        "Exhausted": "Agotado",
        "Sickly": "Enfermo",
        "Dazed": "Aturdido",
        "Angry": "Enfadado",
        "Scared": "Asustado",
        "Save Character Sheet": "Guardar hoja de personaje",
        "Save": "Guardar",
        "Equipment": "Equipo",
        "Equipment:": "Equipo:",
        "Weapons": "Armas",
        "Weapons:": "Armas:",
        "Armor": "Armadura",
        "Armor:": "Armadura:",
        "Inventory": "Inventario",
        "Inventory:": "Inventario:",
        "Cargo": "Carga",
        "Cargo:": "Carga:",
        "Powers": "Poderes",
        "Powers:": "Poderes:",
        "Skills": "Habilidades",
        "Skills:": "Habilidades:",
        "Attributes": "Atributos",
        "Attributes:": "Atributos:",
        "Omens": "Augurios",
        "Omens:": "Augurios:",
        "Silver": "Plata",
        "Silver:": "Plata:",
        "Health:": "Salud:",
        "Health": "Salud",
        "Stress:": "Estrés:",
        "Stress": "Estrés:",
        "Resolve:": "Resolución:",
        "Class:": "Clase:",
        "Class": "Clase",
        "Feature:": "Rasgo:",
        "Trait:": "Rasgo:",
        "Body:": "Cuerpo:",
        "Habit:": "Hábito:",
        "Origin:": "Origen:",
        "Occupation:": "Ocupación:",
        "Background:": "Trasfondo:",
        "Gender:": "Género:",
        "Player:": "Jugador:",
        "XP:": "PX:",
        "Level:": "Nivel:",
        "Rank:": "Rango:",
        "Hit Points:": "Puntos de golpe:",
        "Hit Points": "Puntos de golpe",
        "Armor Tier:": "Nivel de armadura:",
        "Weapon": "Arma",
        "Damage": "Daño",
        "Notes for the GM": "Notas para el MJ",
        "Serious Wound 1 (-1)": "Herida grave 1 (-1)",
        "Serious Wound 2 (-1)": "Herida grave 2 (-1)",
        "Serious Wound 3 (-1)": "Herida grave 3 (-1)",
        "Serious Wound 4 (-1)": "Herida grave 4 (-1)",
        "Critical Wound": "Herida crítica",
        "Composed": "Sereno",
        "Uneasy": "Inquieto",
        "Shaken": "Alterado",
        "Distressed": "Angustiado",
        "Neurotic": "Neurótico",
        "Anxious": "Ansioso",
        "Irrational": "Irracional",
        "Deranged": "Desquiciado",
        "Broken": "Roto",
        "Madness": "Locura",
        "Select a Game": "Elige un juego",
        "+ Add New Game...": "+ Añadir juego nuevo...",
        "Type new game name...": "Escribe el nombre del juego...",
        "PC": "PJ",
        "NPC": "PNJ",
        "Sheet language / Idioma de la hoja": "Idioma de la hoja / Sheet language",
        "English": "English",
        "Spanish / Español": "Spanish / Español",
        "Spanish labels for this sheet and Print to PDF. Official rulebook terms may stay in English.":
            "Etiquetas en español para esta hoja y para Imprimir a PDF. Los términos oficiales del manual pueden quedar en inglés.",
        "Print to PDF opens the browser print dialog. Choose Save as PDF (or Microsoft Print to PDF) as the printer. Long text boxes expand so the full content is included — nothing stays hidden behind a scrollbar.":
            "Imprimir a PDF abre el diálogo de impresión del navegador. Elige Guardar como PDF (o Microsoft Print to PDF). Las cajas de texto largas se expanden para incluir todo el contenido.",
    };

    // Reverse map for switching back to English after Spanish chrome was applied.
    const EN_FROM_ES = {};
    Object.keys(ES).forEach(function (en) {
        EN_FROM_ES[ES[en]] = en;
    });

    function preferredDefault() {
        try {
            const v = localStorage.getItem(STORAGE_KEY);
            if (v === "es" || v === "en") return v;
        } catch (e) {}
        return "en";
    }

    function rememberDefault(code) {
        try {
            localStorage.setItem(STORAGE_KEY, code === "es" ? "es" : "en");
        } catch (e) {}
    }

    function normalize(code) {
        const v = String(code || "en").toLowerCase();
        if (v === "es" || v === "spanish" || v === "español" || v === "espanol") return "es";
        return "en";
    }

    function languageFieldHtml(selected) {
        const sel = normalize(selected);
        return (
            '<div class="sheet-language-field" data-sheet-language-root style="margin:12px 0 14px;padding:12px 14px;border:1px solid rgba(255,255,255,0.25);background:rgba(0,0,0,0.35);">' +
            '<label style="display:block;font-size:13px;color:inherit;">' +
            '<span style="font-weight:bold;letter-spacing:0.04em;text-transform:uppercase;">Sheet language / Idioma de la hoja</span><br>' +
            '<select name="sheet_language" style="width:100%;max-width:420px;margin-top:6px;padding:8px;">' +
            '<option value="en"' +
            (sel === "en" ? " selected" : "") +
            ">English</option>" +
            '<option value="es"' +
            (sel === "es" ? " selected" : "") +
            ">Spanish / Español</option>" +
            "</select></label>" +
            '<p style="margin:8px 0 0;font-size:11px;line-height:1.4;opacity:0.9;">' +
            "Spanish labels for this sheet and Print to PDF. Official rulebook terms may stay in English." +
            "</p></div>"
        );
    }

    function ensureGenerateLanguageControls() {
        // Visible Sheet language boxes are retired — top-bar Language / Idioma is the one control.
        // Strip any leftover visible injects if this legacy file is still loaded.
        const path = (window.location && window.location.pathname) || "";
        if (path.indexOf("/characters") === -1) return;
        document.querySelectorAll("[data-sheet-language-root], .sheet-language-field").forEach(function (el) {
            el.parentNode && el.parentNode.removeChild(el);
        });
    }

    function translateString(text, toEs) {
        const raw = String(text || "");
        const trimmed = raw.replace(/\s+/g, " ").trim();
        if (!trimmed) return null;
        const map = toEs ? ES : EN_FROM_ES;
        if (map[trimmed]) {
            // Preserve trailing colon spacing style from original when possible.
            return map[trimmed];
        }
        // "Character Sheet: Bob" style titles
        if (toEs && trimmed.indexOf("Character Sheet:") === 0) {
            return "Hoja de personaje:" + raw.slice(raw.indexOf(":") + 1);
        }
        if (!toEs && trimmed.indexOf("Hoja de personaje:") === 0) {
            return "Character Sheet:" + raw.slice(raw.indexOf(":") + 1);
        }
        return null;
    }

    function applyText(el, toEs) {
        if (!el || el.closest("script") || el.closest("style")) return;
        // Don't rewrite option values / input values — only visible labels.
        if (el.tagName === "INPUT" || el.tagName === "TEXTAREA" || el.tagName === "SELECT") return;

        if (el.tagName === "OPTION") {
            const next = translateString(el.textContent, toEs);
            if (next != null) el.textContent = next;
            return;
        }

        // Element with only a single text node (typical <label>, <legend>, <button>, <h2>, <small>).
        if (el.childNodes.length === 1 && el.childNodes[0].nodeType === 3) {
            const next = translateString(el.childNodes[0].nodeValue, toEs);
            if (next != null) el.childNodes[0].nodeValue = next;
            return;
        }

        // Mixed nodes: translate direct text children only.
        Array.prototype.forEach.call(el.childNodes, function (node) {
            if (node.nodeType !== 3) return;
            const next = translateString(node.nodeValue, toEs);
            if (next != null) node.nodeValue = next;
        });
    }

    function applySheetLanguage(code) {
        const toEs = normalize(code) === "es";
        const root = document.querySelector(".container") || document.body;
        const tags = "label, legend, button, h2, h3, h4, small, th, p.print-only-banner, a, span, div, p, summary";
        root.querySelectorAll(tags).forEach(function (el) {
            // Skip deep content dumps / GM prompt boxes.
            if (el.closest(".gm-prompt-box")) return;
            if (el.closest("[data-sheet-language-root]") && el.tagName !== "SPAN" && el.tagName !== "P" && el.tagName !== "LABEL") {
                // Still translate the helper copy inside the language field.
            }
            applyText(el, toEs);
        });
        // Options inside selects that are pure UI (PC/NPC).
        root.querySelectorAll("select option").forEach(function (opt) {
            if (opt.value === "PC" || opt.value === "NPC" || !opt.value) applyText(opt, toEs);
        });
        document.documentElement.lang = toEs ? "es" : "en";
        document.body.setAttribute("data-sheet-language", toEs ? "es" : "en");
    }

    function mountSheetPageControls() {
        const sheetRoot = document.querySelector("h2");
        if (!sheetRoot || !/Character Sheet:|Hoja de personaje:/i.test(sheetRoot.textContent || "")) {
            return;
        }
        const seed = document.getElementById("sheet-language-seed");
        const field = document.getElementById("sheet-language-field");
        const current = normalize(
            (document.body.getAttribute("data-sheet-language") ||
                (seed && seed.value) ||
                (field && field.value) ||
                "en")
        );
        if (field) field.value = current;

        const toolbar = document.querySelector(".no-print");
        if (toolbar && !document.querySelector("[data-sheet-language-sheet-control]")) {
            const wrap = document.createElement("label");
            wrap.setAttribute("data-sheet-language-sheet-control", "1");
            wrap.className = "no-print";
            wrap.style.cssText = "display:flex;align-items:center;gap:8px;font-size:13px;color:#ccc;";
            wrap.innerHTML =
                '<span>Sheet language / Idioma</span>' +
                '<select id="sheet-language-select" style="padding:6px;background:#111;color:#eee;border:1px solid #555;">' +
                '<option value="en">English</option>' +
                '<option value="es">Spanish / Español</option>' +
                "</select>";
            toolbar.insertBefore(wrap, toolbar.firstChild);
            const sel = wrap.querySelector("select");
            sel.value = current;
            sel.addEventListener("change", function () {
                const next = normalize(sel.value);
                rememberDefault(next);
                if (field) field.value = next;
                if (seed) seed.value = next;
                document.body.setAttribute("data-sheet-language", next);
                applySheetLanguage(next);
            });
        }
        applySheetLanguage(current);
    }

    function init() {
        ensureGenerateLanguageControls();
        mountSheetPageControls();
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }

    window.TableLedgerSheetLanguage = {
        applySheetLanguage: applySheetLanguage,
        ensureGenerateLanguageControls: ensureGenerateLanguageControls,
        normalize: normalize,
    };
})();

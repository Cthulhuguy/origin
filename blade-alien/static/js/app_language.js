/**
 * App-wide English / Spanish UI language.
 * Nav toggle persists in localStorage + cookie. Character Sheet Print uses the same language.
 */
(function () {
    const STORAGE_KEY = "tableLedger.appLanguage";
    const COOKIE = "tl_lang";

    const ES = {
        // Nav / chrome
        Home: "Inicio",
        Characters: "Personajes",
        Stories: "Historias",
        Sessions: "Sesiones",
        "Media Locker": "Archivo multimedia",
        Table: "Mesa",
        Tutorial: "Tutorial",
        "Sign in": "Iniciar sesión",
        "Create account": "Crear cuenta",
        "Sign out": "Cerrar sesión",
        Library: "Biblioteca",
        "Active Game:": "Juego activo:",
        "Active Game": "Juego activo",
        "Table:": "Mesa:",
        All: "Todos",
        Continue: "Continuar",
        Exit: "Salir",
        "New here?": "¿Nuevo aquí?",
        Language: "Idioma",
        Idioma: "Idioma",
        English: "English",
        Español: "Español",
        "Spanish / Español": "Spanish / Español",

        // Common actions
        Save: "Guardar",
        Delete: "Eliminar",
        Remove: "Quitar",
        Edit: "Editar",
        Cancel: "Cancelar",
        Copy: "Copiar",
        Generate: "Generar",
        Random: "Aleatorio",
        None: "Ninguno",
        Filter: "Filtro",
        "Filter:": "Filtro:",
        PCs: "PJs",
        NPCs: "PNJs",
        PC: "PJ",
        NPC: "PNJ",
        Close: "Cerrar",
        Expand: "Expandir",
        Upload: "Subir",
        Download: "Descargar",
        Search: "Buscar",
        Add: "Añadir",
        Open: "Abrir",
        Join: "Unirse",
        Leave: "Salir",
        Host: "Anfitrión",
        Players: "Jugadores",
        Player: "Jugador",
        "Player:": "Jugador:",

        // Characters
        "Character Roster": "Lista de personajes",
        "Add New Character": "Añadir personaje nuevo",
        "Add Character": "Añadir personaje",
        "Generate character": "Generar personaje",
        "Character Sheet:": "Hoja de personaje:",
        "Print to PDF": "Imprimir a PDF",
        "← Back to Roster": "← Volver a la lista",
        "Back to Roster": "Volver a la lista",
        "Identity & Info": "Identidad e información",
        "Profile picture (PNG or JPEG)": "Foto de perfil (PNG o JPEG)",
        "Profile picture (PNG or JPEG, optional):": "Foto de perfil (PNG o JPEG, opcional):",
        "No picture": "Sin foto",
        "Remove picture": "Quitar foto",
        "Name:": "Nombre:",
        Name: "Nombre",
        "Name me (d6×d8)": "Nómbrame (d6×d8)",
        "Copy into Name": "Copiar al Nombre",
        "Game System:": "Sistema de juego:",
        "Game:": "Juego:",
        Game: "Juego",
        "Type:": "Tipo:",
        Type: "Tipo",
        "Career / Role:": "Carrera / Rol:",
        "Career:": "Carrera:",
        "New note": "Nota nueva",
        Notes: "Notas",
        "Brief Notes (Optional):": "Notas breves (opcional):",
        "Select a Game": "Elige un juego",
        "+ Add New Game...": "+ Añadir juego nuevo...",
        "Type new game name...": "Escribe el nombre del juego...",
        "Sheet language / Idioma de la hoja": "Idioma de la hoja / Sheet language",
        "Sheet language / Idioma": "Idioma de la hoja",
        "Bring to table": "Traer a la mesa",
        "Remove from table": "Quitar de la mesa",
        "Seat at table": "Sentar en la mesa",
        "Save to Admin library": "Guardar en biblioteca Admin",
        "Remove from Admin library": "Quitar de biblioteca Admin",
        "Spanish labels for this sheet and Print to PDF. Official rulebook terms may stay in English.":
            "Etiquetas en español para esta hoja y para Imprimir a PDF. Los términos oficiales del manual pueden quedar en inglés.",
        "Print to PDF opens the browser print dialog. Choose Save as PDF (or Microsoft Print to PDF) as the printer. Long text boxes expand so the full content is included — nothing stays hidden behind a scrollbar.":
            "Imprimir a PDF abre el diálogo de impresión del navegador. Elige Guardar como PDF (o Microsoft Print to PDF). Las cajas de texto largas se expanden para incluir todo el contenido.",

        // Sheet fields
        "Health, Wounds & Stability": "Salud, heridas y estabilidad",
        "Wounds summary:": "Resumen de heridas:",
        "Stability summary:": "Resumen de estabilidad:",
        "Appearance:": "Apariencia:",
        Appearance: "Apariencia",
        "Dark Secrets:": "Secretos oscuros:",
        "Dark Secrets": "Secretos oscuros",
        "— Dark secrets —": "— Secretos oscuros —",
        "Disadvantages:": "Desventajas:",
        Disadvantages: "Desventajas",
        "— Disadvantages —": "— Desventajas —",
        "Advantages:": "Ventajas:",
        Advantages: "Ventajas",
        "— Advantages —": "— Ventajas —",
        "Dramatic Hooks & Relations:": "Ganchos dramáticos y relaciones:",
        "Dramatic Hooks & Relations": "Ganchos dramáticos y relaciones",
        "Narrative, Edges & Flaws": "Narrativa, ventajas y desventajas",
        "Notes & Equipment": "Notas y equipo",
        "Notes & Background:": "Notas y trasfondo:",
        "Expand Notes": "Expandir notas",
        Expand: "Expandir",
        ADD: "AÑADIR",
        Add: "Añadir",
        "Language / Idioma — sheet & Print to PDF": "Idioma — hoja e Imprimir a PDF",
        "Choose Español before Print to PDF so labels print in Spanish. Same control as the top-bar Language / Idioma.":
            "Elige Español antes de Imprimir a PDF para que las etiquetas salgan en español. Es el mismo control que Language / Idioma de la barra superior.",
        "One complete paste for Gemini as Game Master — rules (when needed), this record, and standing table voice.":
            "Un pegado completo para Gemini como Máster — reglas (si hacen falta), este registro y la voz de mesa.",

        "Kin:": "Linaje:",
        "Profession:": "Profesión:",
        "Age:": "Edad:",
        "Weakness:": "Debilidad:",
        Exhausted: "Agotado",
        Sickly: "Enfermo",
        Dazed: "Aturdido",
        Angry: "Enfadado",
        Scared: "Asustado",
        "Save Character Sheet": "Guardar hoja de personaje",
        Equipment: "Equipo",
        "Equipment:": "Equipo:",
        Weapons: "Armas",
        "Weapons:": "Armas:",
        Armor: "Armadura",
        "Armor:": "Armadura:",
        Inventory: "Inventario",
        "Inventory:": "Inventario:",
        Cargo: "Carga",
        "Cargo:": "Carga:",
        Powers: "Poderes",
        "Powers:": "Poderes:",
        Skills: "Habilidades",
        "Skills:": "Habilidades:",
        Attributes: "Atributos",
        "Attributes:": "Atributos:",
        Omens: "Augurios",
        "Omens:": "Augurios:",
        Silver: "Plata",
        "Silver:": "Plata:",
        "Health:": "Salud:",
        Health: "Salud",
        "Stress:": "Estrés:",
        Stress: "Estrés",
        "Resolve:": "Resolución:",
        "Class:": "Clase:",
        Class: "Clase",
        "Feature:": "Rasgo:",
        "Trait:": "Rasgo:",
        "Body:": "Cuerpo:",
        "Habit:": "Hábito:",
        "Origin:": "Origen:",
        "Occupation:": "Ocupación:",
        "Background:": "Trasfondo:",
        "Gender:": "Género:",
        "XP:": "PX:",
        "Level:": "Nivel:",
        "Rank:": "Rango:",
        "Hit Points:": "Puntos de golpe:",
        "Hit Points": "Puntos de golpe",
        "Armor Tier:": "Nivel de armadura:",
        Weapon: "Arma",
        Damage: "Daño",
        "Notes for the GM": "Notas para el MJ",
        "Serious Wound 1 (-1)": "Herida grave 1 (-1)",
        "Serious Wound 2 (-1)": "Herida grave 2 (-1)",
        "Serious Wound 3 (-1)": "Herida grave 3 (-1)",
        "Serious Wound 4 (-1)": "Herida grave 4 (-1)",
        "Critical Wound": "Herida crítica",
        Composed: "Sereno",
        Uneasy: "Inquieto",
        Shaken: "Alterado",
        Distressed: "Angustiado",
        Neurotic: "Neurótico",
        Anxious: "Ansioso",
        Irrational: "Irracional",
        Deranged: "Desquiciado",
        Broken: "Roto",
        Madness: "Locura",

        // Stories / GM
        "GM prompt for Gemini": "Prompt de MJ para Gemini",
        "Generate GM prompt": "Generar prompt de MJ",
        "Generate GM Prompt": "Generar prompt de MJ",
        "Copied. Paste into Gemini.": "Copiado. Pégalo en Gemini.",
        "Prompt ready.": "Prompt listo.",
        "Gemini prompt language / Idioma": "Idioma del prompt de Gemini",
        "English only": "Solo inglés",
        "Spanish only / Solo español": "Solo español",
        "Both — match my language (not dual narration)": "Ambos — según mi idioma (sin narración doble)",
        "Both — English + Español": "Ambos — inglés + español",
        "Save this story": "Guardar esta historia",
        "Save Case to Ledger": "Guardar caso en el libro",
        "Your scenario": "Tu escenario",
        "Custom Scenario": "Escenario personalizado",
        "None / sheet at the table": "Ninguno / hoja en la mesa",
        "— None —": "— Ninguno —",
        "— None (roll in play) —": "— Ninguno (tirar en juego) —",

        // Sessions / table
        Campaigns: "Campañas",
        Modules: "Módulos",
        "Invite code": "Código de invitación",
        "Invite code:": "Código de invitación:",
        "Session notes": "Notas de sesión",
        "Log session": "Registrar sesión",
        "Admin library": "Biblioteca Admin",
        "Forgot password": "Olvidé la contraseña",
        Username: "Usuario",
        Password: "Contraseña",
        Register: "Registrarse",
        Login: "Entrar",

        // Home
        "Set Active Game on Home.": "Elige el juego activo en Inicio.",
        "No story generator for this active game yet.": "Aún no hay generador de historias para este juego activo.",
    };

    const EN_FROM_ES = {};
    Object.keys(ES).forEach(function (en) {
        EN_FROM_ES[ES[en]] = en;
    });

    function normalize(code) {
        const v = String(code || "en").toLowerCase();
        if (v === "es" || v === "spanish" || v === "español" || v === "espanol") return "es";
        return "en";
    }

    function readCookie() {
        const m = document.cookie.match(/(?:^|;\s*)tl_lang=(en|es)/);
        return m ? m[1] : null;
    }

    function writeCookie(code) {
        const v = normalize(code);
        document.cookie = COOKIE + "=" + v + "; path=/; max-age=31536000; SameSite=Lax";
    }

    function getLanguage() {
        try {
            const v = localStorage.getItem(STORAGE_KEY);
            if (v === "es" || v === "en") return v;
        } catch (e) {}
        const c = readCookie();
        if (c) return c;
        return "en";
    }

    function setLanguage(code, opts) {
        const next = normalize(code);
        try {
            localStorage.setItem(STORAGE_KEY, next);
            // Keep legacy sheet default in sync.
            localStorage.setItem("tableLedger.sheetLanguageDefault", next);
        } catch (e) {}
        writeCookie(next);
        document.documentElement.lang = next === "es" ? "es" : "en";
        document.body.setAttribute("data-app-language", next);
        document.body.setAttribute("data-sheet-language", next);
        const navSel = document.getElementById("app-language-select");
        if (navSel && navSel.value !== next) navSel.value = next;
        applyLanguage(next);
        // Sync character sheet hidden field if present.
        const field = document.getElementById("sheet-language-field");
        if (field) field.value = next;
        const seed = document.getElementById("sheet-language-seed");
        if (seed) seed.value = next;
        document.querySelectorAll('input[type="hidden"][name="sheet_language"]').forEach(function (el) {
            el.value = next;
        });
        if (opts && opts.reload) {
            window.location.reload();
        }
        return next;
    }

    function translateString(text, toEs) {
        const raw = String(text || "");
        const trimmed = raw.replace(/\s+/g, " ").trim();
        if (!trimmed) return null;
        const map = toEs ? ES : EN_FROM_ES;
        if (map[trimmed]) return map[trimmed];
        if (toEs && trimmed.indexOf("Character Sheet:") === 0) {
            return "Hoja de personaje:" + raw.slice(raw.indexOf(":") + 1);
        }
        if (!toEs && trimmed.indexOf("Hoja de personaje:") === 0) {
            return "Character Sheet:" + raw.slice(raw.indexOf(":") + 1);
        }
        if (toEs && trimmed.indexOf("Active Game:") === 0) {
            return "Juego activo:" + raw.slice(raw.indexOf(":") + 1);
        }
        if (!toEs && trimmed.indexOf("Juego activo:") === 0) {
            return "Active Game:" + raw.slice(raw.indexOf(":") + 1);
        }
        if (toEs && trimmed.indexOf("Table:") === 0) {
            return "Mesa:" + raw.slice(raw.indexOf(":") + 1);
        }
        if (!toEs && trimmed.indexOf("Mesa:") === 0) {
            return "Table:" + raw.slice(raw.indexOf(":") + 1);
        }
        return null;
    }

    function applyText(el, toEs) {
        if (!el || el.closest("script") || el.closest("style") || el.closest("noscript")) return;
        if (el.id === "app-language-select" || el.closest("#app-language-control")) {
            // Translate the control label, not the option values' meaning beyond dictionary.
        }
        if (el.tagName === "INPUT" || el.tagName === "TEXTAREA") {
            if (el.placeholder) {
                const next = translateString(el.placeholder, toEs);
                if (next != null) el.placeholder = next;
            }
            return;
        }
        if (el.tagName === "SELECT") return;

        if (el.tagName === "OPTION") {
            // Keep Gemini prompt-language labels in English so "English only"
            // never becomes "Solo inglés" inside the generated GM prompt.
            if (el.closest("[data-prompt-language-root]") || (el.parentElement && el.parentElement.name === "prompt_language")) {
                return;
            }
            // Translate common UI options; leave game content values alone when value is long.
            const val = String(el.value || "");
            if (
                !val ||
                val === "PC" ||
                val === "NPC" ||
                val === "en" ||
                val === "es" ||
                val === "both" ||
                val === "__NONE__" ||
                val === "__RANDOM__" ||
                val === "__NEW__" ||
                ES[String(el.textContent || "").trim()] ||
                EN_FROM_ES[String(el.textContent || "").trim()]
            ) {
                const next = translateString(el.textContent, toEs);
                if (next != null) el.textContent = next;
            }
            return;
        }

        if (el.childNodes.length === 1 && el.childNodes[0].nodeType === 3) {
            const next = translateString(el.childNodes[0].nodeValue, toEs);
            if (next != null) el.childNodes[0].nodeValue = next;
            return;
        }
        Array.prototype.forEach.call(el.childNodes, function (node) {
            if (node.nodeType !== 3) return;
            const next = translateString(node.nodeValue, toEs);
            if (next != null) node.nodeValue = next;
        });
    }

    function applyLanguage(code) {
        const toEs = normalize(code) === "es";
        const root = document.body;
        const tags =
            "label, legend, button, h1, h2, h3, h4, h5, small, th, td, a, span, div, p, summary, li, nav, strong, em, option";
        root.querySelectorAll(tags).forEach(function (el) {
            if (el.closest(".gm-prompt-out")) return;
            if (el.tagName === "TEXTAREA") return;
            // Skip huge result dumps.
            if (el.id && /result|prompt-out|story-result/i.test(el.id) && el.tagName !== "BUTTON") return;
            applyText(el, toEs);
        });
        document.documentElement.lang = toEs ? "es" : "en";
        document.body.setAttribute("data-app-language", toEs ? "es" : "en");
        document.body.setAttribute("data-sheet-language", toEs ? "es" : "en");
    }

    function wireLanguageSelect(sel) {
        if (!sel || sel.getAttribute("data-lang-wired")) return;
        sel.setAttribute("data-lang-wired", "1");
        sel.value = getLanguage();
        sel.addEventListener("change", function () {
            setLanguage(sel.value);
        });
    }

    function mountNavControl() {
        let sel = document.getElementById("app-language-select");
        if (!sel) {
            const nav = document.querySelector("nav");
            if (!nav) return;
            const right = nav.children[1] || nav;
            const wrap = document.createElement("label");
            wrap.id = "app-language-control";
            wrap.className = "no-print";
            wrap.style.cssText =
                "display:inline-flex;align-items:center;gap:6px;margin-left:12px;font-size:13px;color:#eee;vertical-align:middle;";
            wrap.innerHTML =
                '<span style="font-weight:bold;color:#7ec8ff;">Language / Idioma</span>' +
                '<select id="app-language-select" aria-label="Language / Idioma" style="padding:4px 10px;background:#0b1220;color:#fff;border:1px solid #4da6ff;border-radius:4px;font-weight:bold;">' +
                '<option value="en">English</option>' +
                '<option value="es">Español</option>' +
                "</select>";
            right.appendChild(wrap);
            sel = wrap.querySelector("select");
        }
        wireLanguageSelect(sel);
    }

    function ensureHiddenSheetLanguage(form, code) {
        if (!form) return;
        let input = form.querySelector('input[type="hidden"][name="sheet_language"]');
        if (!input) {
            // Remove any leftover visible Sheet language / Idioma de la hoja boxes.
            form.querySelectorAll("[data-sheet-language-root], .sheet-language-field").forEach(function (el) {
                el.parentNode && el.parentNode.removeChild(el);
            });
            form.querySelectorAll('select[name="sheet_language"]').forEach(function (sel) {
                const root = sel.closest("[data-sheet-language-root], .sheet-language-field, label");
                if (root && root.parentNode) root.parentNode.removeChild(root);
                else if (sel.parentNode) sel.parentNode.removeChild(sel);
            });
            input = document.createElement("input");
            input.type = "hidden";
            input.name = "sheet_language";
            form.appendChild(input);
        }
        input.value = normalize(code);
    }

    function ensureGenerateLanguageControls() {
        // Characters page: one Language / Idioma control lives in the top nav.
        // Do not inject visible "Sheet language / Idioma de la hoja" blocks per form.
        const path = (window.location && window.location.pathname) || "";
        if (path.indexOf("/characters") === -1) return;
        const def = getLanguage();
        document.querySelectorAll(".game-generator form").forEach(function (form) {
            if (!form) return;
            const action = (form.getAttribute("action") || form.action || "").toString();
            if (action.indexOf("/characters/generate/") === -1) return;
            ensureHiddenSheetLanguage(form, def);
        });
        document.querySelectorAll('form[method="POST"]').forEach(function (form) {
            if (form.closest(".game-generator")) return;
            if (!form.querySelector('select[name="game"]') || !form.querySelector('input[name="name"]')) return;
            ensureHiddenSheetLanguage(form, def);
        });
        // Strip any duplicate visible language boxes left from older JS.
        document.querySelectorAll("[data-sheet-language-root], .sheet-language-field").forEach(function (el) {
            el.parentNode && el.parentNode.removeChild(el);
        });
    }

    function mountSheetPageControls() {
        const sheetRoot = document.querySelector("h2");
        const onSheet =
            sheetRoot && /Character Sheet:|Hoja de personaje:/i.test(sheetRoot.textContent || "");
        if (!onSheet) return;

        const current = getLanguage();
        const seed = document.getElementById("sheet-language-seed");
        const field = document.getElementById("sheet-language-field");
        if (field) field.value = current;
        if (seed) seed.value = current;
        // One Language / Idioma control: the yellow banner (#sheet-lang-banner).
        // Do not inject extra sheet-language selects on this page.
        document.querySelectorAll("[data-sheet-language-root], .sheet-language-field").forEach(function (el) {
            el.parentNode && el.parentNode.removeChild(el);
        });
    }

    function ensurePrintUsesLanguage() {
        window.addEventListener("beforeprint", function () {
            applyLanguage(getLanguage());
        });
        // Also wrap Print buttons so language is applied before dialog opens.
        function wrapPrint(btn) {
            if (!btn || btn.getAttribute("data-lang-print")) return;
            btn.setAttribute("data-lang-print", "1");
            btn.addEventListener(
                "click",
                function () {
                    applyLanguage(getLanguage());
                },
                true
            );
        }
        wrapPrint(document.getElementById("print-sheet-btn"));
        wrapPrint(document.getElementById("print-sheet-btn-bottom"));
    }

    function init() {
        mountNavControl();
        const lang = getLanguage();
        writeCookie(lang);
        document.body.setAttribute("data-app-language", lang);
        ensureGenerateLanguageControls();
        mountSheetPageControls();
        applyLanguage(lang);
        ensurePrintUsesLanguage();
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }

    window.TableLedgerAppLanguage = {
        getLanguage: getLanguage,
        setLanguage: setLanguage,
        applyLanguage: applyLanguage,
        normalize: normalize,
        ES: ES,
    };
    // Back-compat for older sheet_language hooks.
    window.TableLedgerSheetLanguage = {
        applySheetLanguage: applyLanguage,
        ensureGenerateLanguageControls: ensureGenerateLanguageControls,
        normalize: normalize,
    };
})();

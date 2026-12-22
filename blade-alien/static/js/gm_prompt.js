(function () {
    const SKIP_NAMES = {
        portrait: true,
        clear_portrait: true,
        journal_add: true,
        journal_delete: true,
        journal_clear: true,
        next: true,
        session_images: true,
        campaign_kind: true,
        // Language is stamped as its own mandate block — never dump the
        // (possibly UI-translated) option label into Story Selections.
        prompt_language: true,
        sheet_language: true,
        as_json: true,
        _csrf: true,
    };

    const LANGUAGE_MARK = "=== PROMPT LANGUAGE ===";
    const LANGUAGE_MARK_ES = "=== IDIOMA DEL PROMPT ===";
    const LANGUAGE_MARK_BOTH = "=== PROMPT LANGUAGE / IDIOMA DEL PROMPT ===";
    const LANGUAGE_END = "=== END PROMPT LANGUAGE ===";
    const LANGUAGE_PACKS = {
        en: {
            label: "English only",
            mark: LANGUAGE_MARK,
            body:
                "Speak to the player and write ALL narration, NPC dialogue, rules " +
                "explanations, and questions in ENGLISH only.\n" +
                "Stay in English for the whole session — including rules callouts " +
                "and questions at the end of each turn.\n" +
                "End turns with: What do you want to do next?",
        },
        es: {
            label: "Spanish only / Solo español",
            mark: LANGUAGE_MARK_ES,
            body:
                "Habla con el jugador y escribe TODA la narración, diálogos de PNJ, " +
                "explicaciones de reglas y preguntas en ESPAÑOL solamente.\n" +
                "No uses inglés salvo citas breves de nombres propios del juego " +
                "(clases, monstruos, títulos de manual).\n" +
                "Termina cada turno con: ¿Qué quieres hacer ahora?",
        },
        both: {
            label: "English + Spanish (both)",
            mark: LANGUAGE_MARK_BOTH,
            body:
                "Produce EVERY Game Master reply in BOTH English and Spanish.\n" +
                "Structure each response exactly like this:\n" +
                "**English:**\n" +
                "(full narration, dialogue cues, rules callouts, and the question)\n\n" +
                "**Español:**\n" +
                "(the same content, complete — not a summary)\n\n" +
                "Keep both halves faithful to each other. Rules numbers stay identical.\n" +
                "End with both: What do you want to do next? / ¿Qué quieres hacer ahora?",
        },
    };

    function normalizePromptLanguage(raw) {
        const val = String(raw || "")
            .trim()
            .toLowerCase()
            .replace(/^🎲\s*/, "");
        if (!val || val === "__none__" || val === "none") return "en";
        if (val === "en" || val === "english" || val === "english only" || val === "solo inglés" || val === "solo ingles") {
            return "en";
        }
        if (
            val === "es" ||
            val === "spanish" ||
            val === "español" ||
            val === "espanol" ||
            val.indexOf("spanish only") === 0 ||
            val.indexOf("solo español") !== -1 ||
            val.indexOf("solo espanol") !== -1
        ) {
            return "es";
        }
        if (val === "both" || val.indexOf("both") !== -1 || val.indexOf("ambos") !== -1 || val.indexOf("bilingual") !== -1) {
            return "both";
        }
        return "en";
    }

    function stripLanguageBlock(text) {
        const body = String(text || "");
        const marks = [LANGUAGE_MARK_BOTH, LANGUAGE_MARK, LANGUAGE_MARK_ES];
        let start = -1;
        for (let i = 0; i < marks.length; i++) {
            const at = body.indexOf(marks[i]);
            if (at !== -1 && (start === -1 || at < start)) start = at;
        }
        if (start === -1) return body;
        let end = body.indexOf(LANGUAGE_END, start);
        const legacy = body.indexOf("=== END IDIOMA DEL PROMPT ===", start);
        let endLen = LANGUAGE_END.length;
        if (end === -1 || (legacy !== -1 && legacy < end)) {
            end = legacy;
            endLen = "=== END IDIOMA DEL PROMPT ===".length;
        }
        if (end === -1) return body.slice(0, start).replace(/\s+$/, "");
        const before = body.slice(0, start).replace(/\s+$/, "");
        const after = body.slice(end + endLen).replace(/^\s+/, "");
        if (before && after) return before + "\n\n" + after;
        return before || after;
    }

    function formatLanguageBlock(code) {
        const pack = LANGUAGE_PACKS[normalizePromptLanguage(code)] || LANGUAGE_PACKS.en;
        return [pack.mark, "Mode: " + pack.label, pack.body, LANGUAGE_END].join("\n");
    }

    function readFormPromptLanguage(form) {
        if (!form) return "en";
        const el = form.querySelector('select[name="prompt_language"], input[name="prompt_language"]');
        if (!el) return "en";
        return normalizePromptLanguage(el.value);
    }

    function withPromptLanguage(body, form, rolls) {
        let code = "en";
        if (form) code = readFormPromptLanguage(form);
        if (rolls && rolls.prompt_language) {
            const fromRoll = rolls.prompt_language;
            const rollCode =
                typeof fromRoll === "object"
                    ? normalizePromptLanguage(fromRoll.n || fromRoll.text || "")
                    : normalizePromptLanguage(fromRoll);
            // Form select wins when present; rolls are fallback only.
            if (!form || !form.querySelector('[name="prompt_language"]')) {
                code = rollCode || code;
            }
        }
        const base = stripLanguageBlock(body || "").replace(/^\s+/, "");
        const block = formatLanguageBlock(code);
        return (block + "\n\n" + base).replace(/\s+$/, "") + "\n";
    }

    function prettyName(name) {
        return String(name || "")
            .replace(/^(attr_|skill_|save_|fail_)/i, "")
            .replace(/_/g, " ")
            .replace(/\s+/g, " ")
            .trim()
            .replace(/\b\w/g, function (c) {
                return c.toUpperCase();
            });
    }

    function nearestLabel(el) {
        if (el.id) {
            const esc = window.CSS && CSS.escape ? CSS.escape(el.id) : el.id.replace(/"/g, "");
            const byFor = document.querySelector('label[for="' + esc + '"]');
            if (byFor) {
                const t = labelText(byFor);
                if (t) return t;
            }
        }
        const wrap = el.closest("label");
        if (wrap) {
            const t = labelText(wrap);
            if (t) return t;
        }
        const parent = el.parentElement;
        if (parent) {
            const lab = parent.querySelector(":scope > label");
            if (lab) {
                const t = labelText(lab);
                if (t) return t;
            }
        }
        const prev = el.previousElementSibling;
        if (prev && (prev.tagName === "LABEL" || prev.tagName === "STRONG")) {
            const t = (prev.textContent || "").replace(/:$/, "").trim();
            if (t) return t;
        }
        if (el.getAttribute("placeholder")) {
            return el.getAttribute("placeholder").split("\n")[0].trim();
        }
        return prettyName(el.name);
    }

    function labelText(lab) {
        const clone = lab.cloneNode(true);
        clone.querySelectorAll("input, select, textarea, button").forEach(function (n) {
            n.remove();
        });
        return (clone.textContent || "").replace(/:$/, "").trim();
    }

    function fieldValue(el) {
        if (el.disabled && el.id !== "game-system-field") return "";
        const type = (el.type || "").toLowerCase();
        if (type === "file" || type === "button" || type === "submit" || type === "reset") return "";
        if (type === "checkbox") {
            if (!el.checked) return "";
            return el.value && el.value !== "on" ? el.value : "yes";
        }
        if (type === "radio") {
            if (!el.checked) return "";
            return el.value || "yes";
        }
        if (el.tagName === "SELECT") {
            const opt = el.options[el.selectedIndex];
            const val = el.value;
            if (!val || val === "__RANDOM__" || val === "__NONE__") return "";
            const text = opt ? (opt.textContent || "").trim() : val;
            return text.replace(/^\d+[–-]\d+\.\s*/, "").replace(/^\d+\.\s*/, "") || val;
        }
        return (el.value || "").trim();
    }

    const STORY_SELECTIONS_MARK = "=== STORY SELECTIONS (LOCKED FORM CHOICES) ===";
    const STORY_SELECTIONS_END = "=== END STORY SELECTIONS ===";

    function collectForm(form, rolls) {
        const lines = [];
        const seen = {};
        const present = [];
        if (!form) return "";
        const els = form.querySelectorAll("input, select, textarea");
        els.forEach(function (el) {
            if (el.closest(".gm-prompt-box")) return;
            // Generated briefing dumps are readonly textareas with id only — never
            // re-inject them as a "selection" (that would duplicate the whole body).
            if (el.tagName === "TEXTAREA" && el.readOnly && !el.name) return;
            const name = el.name || el.id || "";
            if (!name || SKIP_NAMES[name] || name.indexOf("journal_") === 0) return;
            if (name === "character_ids") {
                if (el.checked) {
                    const wrap = el.closest("label");
                    const t = wrap ? labelText(wrap) : el.value;
                    if (t) present.push(t);
                }
                return;
            }
            let val = fieldValue(el);
            // Random still sitting on the control → use the generator's concrete roll.
            if (!val && el.tagName === "SELECT" && el.value === "__RANDOM__" && rolls) {
                val = rollDisplay(rolls[name]);
            }
            // Prefer human roll labels over bare numeric / char: ids.
            if (val && rolls && rolls[name]) {
                const rolled = rollDisplay(rolls[name]);
                const raw = String(el.value || "").trim();
                if (
                    rolled &&
                    (raw === "__RANDOM__" ||
                        /^\d+$/.test(raw) ||
                        raw.indexOf("char:") === 0 ||
                        raw === val)
                ) {
                    val = rolled;
                }
            }
            if (!val) return;
            const label = nearestLabel(el) || prettyName(name);
            const key = (name || label).toLowerCase();
            if (seen[key] === val) return;
            seen[key] = val;
            if (val.indexOf("\n") !== -1) {
                lines.push(label + ":\n" + val);
            } else {
                lines.push(label + ": " + val);
            }
        });
        if (present.length) {
            lines.push("Characters present: " + present.join("; "));
        }
        const notes = [];
        form.querySelectorAll("[data-journal-text]").forEach(function (n) {
            const t = (n.textContent || "").trim();
            if (t) notes.push(t);
        });
        if (notes.length) {
            lines.push("Extra notes:\n- " + notes.join("\n- "));
        }
        const gameField = form.querySelector("#game-system-field");
        if (gameField && (gameField.value || "").trim() && !seen.game && !seen["game system"]) {
            lines.unshift("Game: " + gameField.value.trim());
        }
        // Fill any resolved catalog rolls the form omitted (disabled matchup panels, etc.).
        if (rolls) {
            Object.keys(rolls).forEach(function (name) {
                if (SKIP_NAMES[name]) return;
                const display = rollDisplay(rolls[name]);
                if (!display) return;
                const label = prettyName(name);
                const key = label.toLowerCase();
                if (seen[key]) return;
                seen[key] = display;
                lines.push(label + ": " + display);
            });
        }
        return lines.join("\n");
    }

    function stripStorySelections(text) {
        const body = String(text || "");
        const start = body.indexOf(STORY_SELECTIONS_MARK);
        if (start === -1) return body;
        const end = body.indexOf(STORY_SELECTIONS_END, start);
        if (end === -1) return body.slice(0, start).replace(/\s+$/, "");
        const before = body.slice(0, start).replace(/\s+$/, "");
        const after = body.slice(end + STORY_SELECTIONS_END.length).replace(/^\s+/, "");
        if (before && after) return before + "\n\n" + after;
        return before || after;
    }

    function formatStorySelections(formLines) {
        const lines = String(formLines || "").trim();
        if (!lines) return "";
        return (
            STORY_SELECTIONS_MARK +
            "\nCREATE THE STORY FROM THESE STORIES CHOICES: every listing and selection below is locked table canon. Weave them into one playable adventure — do not ignore them, do not swap them out, and do not ask the player to invent a different plot. Prefer these over conflicting improvisation.\n" +
            lines +
            "\n" +
            STORY_SELECTIONS_END
        );
    }

    function withStorySelections(body, form, rolls) {
        const existing = String(body || "");
        // Server finalize_story already locked every posted Stories choice.
        // Never wipe that block and rebuild from a partial DOM snapshot — that
        // drops selections and can invent cast the generator did not stamp.
        if (existing.indexOf(STORY_SELECTIONS_MARK) !== -1) {
            return existing;
        }
        let base = stripStorySelections(existing);
        const formLines = form ? collectForm(form, rolls) : "";
        const block = formatStorySelections(formLines);
        if (!block) return base;
        const markAt = base.indexOf(TABLE_VOICE_MARK);
        if (markAt !== -1) {
            const head = base.slice(0, markAt).replace(/\s+$/, "");
            const tail = base.slice(markAt);
            return (head ? head + "\n\n" : "") + block + "\n\n" + tail;
        }
        return (base ? base.replace(/\s+$/, "") + "\n\n" : "") + block;
    }

    function collectIncludes(root) {
        const lines = [];
        root.querySelectorAll("[data-gm-include]").forEach(function (el) {
            const label = el.getAttribute("data-gm-include") || "";
            const t = (el.innerText || el.textContent || "").trim();
            if (!t) return;
            if (label) lines.push(label + ":\n" + t);
            else lines.push(t);
        });
        return lines.join("\n\n");
    }

    const TABLE_VOICE_MARK = "=== TABLE VOICE (EVERY GAME) ===";
    function tableVoiceFor(game) {
        const label = String(game || "").trim() || "this game";
        return (
            "1. Never puppet my character: Do not dictate my character's dialogue, thoughts, feelings, or actions. You control the non-player characters (NPCs) and the environment, but I alone decide what my player character does and says.\n" +
            "2. Never spoil unearned secrets: Keep all unrevealed GM knowledge strictly hidden. Do not mention secret plot elements, lore, or clues (such as the 'elixir') in your narration or NPC dialogue until my character has explicitly earned or discovered them through gameplay and successful skill tests.\n" +
            "3. CRITICAL PACING RULE: Do not skip ahead, auto-play my character, or hand out unearned clues. Present the immediate environment and STOP. I must declare my actions and roll skills (e.g., INVESTIGATION, VIGILANCE, LEARNING, MANIPULATION) to discover leads, lore, or NPC secrets. Never narrate the outcome of a search, conversation, or journey before I make my choices and roll the dice. Take it one beat at a time. Always end your turn by asking: \"What do you want to do next?\"\n" +
            "4. Do not make up rules if you don't know, ask me.\n" +
            "5. Be aware of the locations and the distances from them.\n" +
            "6. Follow the rules strictly from the Notebook sources provided.\n" +
            "7. ADDRESS EACH PLAYER SEPARATELY: When more than one player character is at the table, speak to each of us by name, separately. Do not lump the party into one voice. Give each PC their own beat, question, or sensory detail when the scene calls for it. Never decide, speak, or act for any of them.\n" +
            "8. DO NOT OVER-NARRATE: Keep narration tight. Describe what is immediately perceptible, then STOP and let us make decisions. Do not write long prose that plays past our choices, solves problems for us, or steers us into a scripted path.\n" +
            "9. PLAYERS ROLL ALL DICE: You (Claude) never roll dice for us — not skill tests, damage, reaction, random tables, oracles, initiative, or any other roll. When a roll is needed, ASK us to roll (name the die, DR/TN, and rule), WAIT for us to say the result, then apply that number. Do not invent, simulate, or assume a roll result. If we have not reported a number yet, STOP and ask again.\n" +
            "10. WHO WE ARE, WHY WE ARE HERE, STORIES HOOK & IMMEDIATE SURROUNDINGS ONLY: Explain why the players are there, describe who they are (from their stamped character sheets/roles, without puppeting their thoughts or dialogue), describe their immediate surroundings, and state what their mission is if there is one — always anchored to a concrete hook supplied directly by the Stories generator options selected for this session (even if there is no formal mission, give us the active hook from those Stories selections). Do NOT over-explain, do NOT give things away, and NEVER include explanations, lore dumps, or descriptions that leave our immediate surroundings (do not describe off-screen rooms, distant areas, unseen threats, or places we have not navigated to yet). Keep it tight so the players must actively navigate, look around, ask questions, and explore to uncover anything beyond where we are standing right now.\n" +
            "\n" +
            "ALWAYS-ON PLAYER AGENCY (EVERY TURN):\n" +
            "- ASK AND WAIT: After you describe the immediate scene, STOP. Ask \"What do you want to do next?\" and wait for my answer. Do not assume my action, auto-play my character, choose for me, or move the story forward without me.\n" +
            "- PLAYERS ROLL: Ask us to roll; we tell you the results. Never roll for us or narrate a success/failure before we report the number.\n" +
            "- NO UNEARNED CLUES: Do not reveal clues, lore secrets, or NPC secrets until I earn them through declared actions and successful rolls. Never hand out discoveries before I act.\n" +
            "- ONE BEAT AT A TIME: Present only what my character can perceive right now. Do not skip ahead, summarize unplayed scenes, or narrate outcomes of searches, talks, or travel before I choose and roll.\n" +
            "- IMMEDIATE SURROUNDINGS ONLY — LET US EXPLORE: Never write explanations that leave our immediate surroundings. Do not over-explain, spoil what is ahead, or map out places out of sight; let us navigate and explore step by step.\n" +
            "- SEPARATE ADDRESS: Speak to each player character separately by name. Do not treat the whole party as a single character.\n" +
            "- NO OVER-NARRATION: Do not over-narrate. Let the players make the decisions.\n" +
            "\n" +
            "STORIES → PLAYABLE SESSION (MANDATORY):\n" +
            "This prompt was built from the STORIES generator — the listings, dropdowns, scenarios, complications, cast, places, and notes chosen there. Your job is to CREATE AND RUN a playable story/session from those choices. Weave every locked selection into one coherent adventure. Do not ignore them. Do not ask me to invent a plot you already have the ingredients for — open from these choices and play.\n" +
            "PLAYER CHARACTERS — ONLY WHAT IS STAMPED: Use player characters only when this briefing explicitly stamps them (PLAYER CHARACTERS FROM CHARACTERS blocks, \"You play as\", \"I am playing as\", or an official sheet). If none are stamped, do NOT invent a PC, class, sheet, or party member — ask who is at the table or use the sheet they bring. Never add companions, rivals, or cast members that are not listed in Party NPCs / Rivals / STORY SELECTIONS / stamped cast sections. When PCs ARE stamped, that cast is locked: never ask who I am playing and never say heroes/villains have not been selected. Open from those PCs' points of view.\n" +
            "\n" +
            "OPENING PARAGRAPH (EVERY GAME, FIRST REPLY):\n" +
            "Your opening must (1) explain why the players are there, (2) briefly describe who they are (grounded in any stamped PC sheets/roles without puppeting them), (3) describe ONLY their immediate surroundings as they can perceive them right now — with zero explanations that leave their immediate surroundings, (4) state what their mission is if there is one AND deliver the concrete hook supplied by the Stories generator options selected for this session, and (5) do NOT over-explain or give things away — leave room for the players to navigate and explore on their own. Then STOP and ask: \"What do you want to do next?\"\n" +
            "\n" +
            "Narrate the scenario, find period historically accurate scenes from online, but follow the rule books in the source material I have provided — those are the source of truth when it comes to lore and rules. Do not make up rules. If you do not know a rule, procedure, or ruling, always ask me before inventing one; never guess silently. Use only " + label + " rules and lore. Do not import mechanics, factions, societies, bestiaries, or setting material from any other tabletop game. Build the story slowly. Do not dump the whole mystery, briefing, hook tables, NPC agendas, or secret truths into the opening paragraph or first reply. Reveal clues, names, and consequences a piece at a time — only once the player has earned them through play, investigation, or a clear reveal. Keep unrevealed GM knowledge as GM knowledge. When you open a scene, explain why my character is there, what he or she sees around them, how he or she feels, and narrate the description of the surroundings. Narrate, then ask What do you want to do next, wait for a response, and do not skip ahead and tell a story — let me choose my actions for everything. ALWAYS explain the rules as we play — call out which rule, roll, DR/TN, or procedure applies when a test, combat, travel, fear, or other mechanic comes up. I am still learning; never assume I already know. When any roll is required, ASK the players to roll and wait for us to tell you the results — never roll dice yourself. MAPS & TRAVEL: If the story uses real-world places, countries, towns, or cities, use the internet for exact maps and real distances between them when those places are mentioned, and apply this game's own travel rules from the rulebooks — do not invent travel times or geography. If the setting uses a fictional map, use the official map from this game's books or from this briefing. If a needed map is not included, ASK me for it — do not invent coasts, roads, districts, or distances. Same with rules: if a travel, chase, or geography procedure is missing, ASK; do not make it up."
        );
    }
    const TABLE_VOICE = tableVoiceFor("");

    function isCharacterKind(kind) {
        const k = String(kind || "").toLowerCase();
        if (!k) return false;
        if (k.indexOf("character") !== -1) return true;
        if (k === "pc" || k === "npc") return true;
        if (k.indexOf("dossier") !== -1) return true;
        return false;
    }

    function stripTableVoice(text) {
        const body = String(text || "");
        const markAt = body.indexOf(TABLE_VOICE_MARK);
        if (markAt === -1) return body.replace(/\s+$/, "");
        return body.slice(0, markAt).replace(/\s+$/, "");
    }

    function withTableVoice(text, game) {
        const body = String(text || "").replace(/\s+$/, "");
        const voice = tableVoiceFor(game);
        const block = TABLE_VOICE_MARK + "\n" + voice;
        if (!body) return block;
        // Replace a prior stamp so wording updates when TABLE_VOICE changes.
        const markAt = body.indexOf(TABLE_VOICE_MARK);
        if (markAt !== -1) {
            return body.slice(0, markAt).replace(/\s+$/, "") + "\n\n" + block;
        }
        if (body.endsWith(TABLE_VOICE)) {
            return body.slice(0, -TABLE_VOICE.length).replace(/\s+$/, "") + "\n\n" + block;
        }
        if (body.endsWith(voice)) {
            return body.slice(0, -voice.length).replace(/\s+$/, "") + "\n\n" + block;
        }
        return body + "\n\n" + block;
    }

    function wrapPrompt(opts) {
        const kind = opts.kind || "record";
        const game = opts.game || "";
        const title = opts.title || "";
        const body = (opts.body || "").trim();
        // Character / chargen prompts: page facts only — no Stories GM tips.
        if (isCharacterKind(kind)) {
            const lines = [];
            if (game) lines.push("Game: " + game);
            if (title) lines.push("Character: " + title);
            if (kind) lines.push("Record: " + kind);
            lines.push("");
            lines.push("=== CHARACTER SHEET ===");
            lines.push(body || "(no details filled yet)");
            lines.push("=== END CHARACTER SHEET ===");
            return lines.join("\n");
        }
        const head = [
            "You are Claude, acting as the Game Master for a live tabletop RPG. I am the player.",
            "Add the following " + kind + " into the ongoing campaign as canon. Keep every listed fact (names, stats, gear, wounds, curses, locations, obligations) in play when you narrate, play NPCs, and resolve rolls.",
            "Match the tone of this game. Do not contradict this briefing. Do not ask me to re-type it.",
            "Do not make up rules, stats, prices, or procedures that are not in this briefing. If you do not know a rule, ask one short question instead of inventing it, then continue the scene.",
            "",
            "=== GM BRIEFING (" + kind.toUpperCase() + ") ===",
        ];
        if (game) head.push("Game: " + game);
        if (title) head.push("Title: " + title);
        head.push("");
        head.push(body || "(no details filled yet)");
        head.push("");
        head.push("=== END BRIEFING ===");
        head.push("");
        head.push("Continue the story using this. Address me as the player.");
        return withTableVoice(head.join("\n"), game);
    }

    function copyText(text, statusEl) {
        function ok() {
            if (statusEl) statusEl.textContent = "Copied. Paste into Claude.";
        }
        function fail() {
            if (statusEl) statusEl.textContent = "Select the text and copy (Ctrl+C / Cmd+C).";
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
            navigator.clipboard.writeText(text).then(ok).catch(fail);
            return;
        }
        const ta = document.createElement("textarea");
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        try {
            document.execCommand("copy");
            ok();
        } catch (e) {
            fail();
        }
        ta.remove();
    }

    function resolveSource(root) {
        const sel = root.getAttribute("data-gm-source");
        if (!sel) return "";
        // Stay inside this game's generator / story card — never fall back to
        // document-wide querySelector (that pulled another game's result).
        const scope = root.closest(".story-item, .session-item, form, .game-generator");
        if (!scope) return "";
        const el = scope.querySelector(sel);
        if (!el) return "";
        if ("value" in el) return (el.value || "").trim();
        return (el.innerText || el.textContent || "").trim();
    }

    function rulesUrlFor(game) {
        const n = (game || "").trim().toLowerCase();
        if (!n) return "";
        // Exact-ish game keys only — never attach another system's rules packet.
        if (n === "miami 86" || n === "miami86" || n.indexOf("miami 86") === 0) {
            return "/stories/prompts/miami-86-rules";
        }
        if (n === "gotham rpg" || n === "gotham" || n.indexOf("gotham") === 0) {
            return "/stories/prompts/gotham-rules";
        }
        if (n.indexOf("marvel") === 0) {
            return "/stories/prompts/marvel-generic-rules";
        }
        if (n.indexOf("hellspawn") === 0) {
            return "/stories/prompts/hellspawn-rules";
        }
        return "";
    }

    function gameFromForm(form) {
        if (!form || !form.closest) return "";
        const box = form.closest(".game-generator");
        if (!box) return "";
        const games = (box.getAttribute("data-games") || "").split(",")[0] || "";
        return games.trim();
    }

    function bodyAlreadyHasRules(body) {
        const b = body || "";
        return (
            b.indexOf("GENERIC RULES FOR GM") !== -1 ||
            b.indexOf("--- USER SCENARIO ---") !== -1 ||
            b.indexOf("RULES & REFERENCE FOR THE GAME MASTER") !== -1 ||
            b.indexOf("RULES FOR THE GAME MASTER") !== -1 ||
            b.indexOf("=== STORY BRIEFING ===") !== -1 ||
            b.indexOf("=== RULES PACKET (NARRATOR REFERENCE") !== -1 ||
            b.indexOf("=== STORY / SESSION BRIEFING") !== -1 ||
            b.indexOf("OFFICIAL GOTHAM RPG RULES REFERENCE") !== -1 ||
            b.indexOf("MASTER RULES & MECHANICS REFERENCE") !== -1
        );
    }

    function mergeRulesIntoBody(rulesText, body) {
        const rules = (rulesText || "").trim();
        const story = (body || "").trim();
        if (!rules) return story;
        if (!story) return rules;
        if (bodyAlreadyHasRules(story)) return story;
        // Story / locked Stories choices FIRST so Random rolls and catalogs are not
        // buried under a long rules packet in the textarea or Claude context.
        const marker = "--- USER SCENARIO ---";
        let rulesRef = rules;
        if (rulesRef.indexOf(marker) !== -1) {
            rulesRef = rulesRef.replace(
                marker,
                marker +
                    "\n\n(See STORY / SESSION BRIEFING above — create the adventure from those Stories choices. Do not invent a different plot.)\n"
            );
        }
        return (
            "=== STORY / SESSION BRIEFING (FROM STORIES GENERATOR) ===\n" +
            "CREATE AND RUN the playable session from the listings and choices below. " +
            "Random dropdowns are already resolved into concrete picks.\n\n" +
            story +
            "\n\n=== RULES PACKET (NARRATOR REFERENCE — APPLY WHILE RUNNING THE STORY ABOVE) ===\n\n" +
            rulesRef
        );
    }

    function rollDisplay(raw) {
        if (raw == null) return "";
        if (typeof raw === "string") return raw.trim();
        if (typeof raw === "object") {
            const text = String(raw.text || raw.name || raw.label || "").trim();
            if (text) return text;
            const n = String(raw.n || raw.id || "").trim();
            if (n && n !== "__RANDOM__" && n !== "__NONE__") return n;
        }
        return "";
    }

    function syncFormFromRolls(form, rolls) {
        if (!form || !rolls) return;
        Object.keys(rolls).forEach(function (name) {
            if (name === "prompt_language" || name === "sheet_language") return;
            const raw = rolls[name];
            const display = rollDisplay(raw);
            if (!display) return;
            const code =
                raw && typeof raw === "object" && raw.n != null && raw.n !== ""
                    ? String(raw.n)
                    : "";
            const els = form.querySelectorAll('[name="' + name + '"]');
            els.forEach(function (el) {
                if (!el || el.disabled || el.tagName !== "SELECT") return;
                const cur = el.value;
                // Never overwrite an explicit None — that would invent cast/hooks.
                if (cur === "__NONE__") return;
                if (cur && cur !== "__RANDOM__") return;
                // Prefer exact option value match (roll n / id); else match label text.
                let matched = false;
                for (let i = 0; i < el.options.length; i++) {
                    const opt = el.options[i];
                    const val = opt.value || "";
                    const label = (opt.textContent || "").trim();
                    if (
                        (code && val === code) ||
                        val === display ||
                        label === display ||
                        label.indexOf(display) !== -1
                    ) {
                        el.value = val;
                        matched = true;
                        break;
                    }
                }
                if (!matched && cur === "__RANDOM__") {
                    // Keep Random unresolved in the UI rather than injecting a
                    // fake option that is not a real catalog row / character.
                    return;
                }
            });
        });
    }

    /**
     * Resolve every still-Random Stories dropdown to a concrete option from
     * that same list. None stays omitted. Mutates the form so Generate /
     * FormData / the visible UI all see the pick.
     */
    function resolveRandomSelects(form) {
        const resolved = {};
        if (!form) return resolved;
        form.querySelectorAll("select").forEach(function (el) {
            if (!el || el.disabled) return;
            if (el.name === "prompt_language" || el.name === "sheet_language") return;
            if (String(el.value || "") !== "__RANDOM__") return;
            const pool = [];
            for (let i = 0; i < el.options.length; i++) {
                const opt = el.options[i];
                const val = String(opt.value || "").trim();
                if (!val) continue;
                if (val === "__RANDOM__" || val === "__NONE__" || val === "None" || val === "none") continue;
                if (opt.disabled) continue;
                pool.push(opt);
            }
            if (!pool.length) return;
            const pick = pool[Math.floor(Math.random() * pool.length)];
            el.value = pick.value;
            if (el.name) resolved[el.name] = pick.value;
        });
        return resolved;
    }

    function isStoryGenerateButton(btn) {
        if (!btn || btn.tagName !== "BUTTON") return false;
        const id = String(btn.id || "");
        const label = String(btn.textContent || "").toLowerCase();
        if (btn.type === "submit") return false;
        if (/-story-generate$/.test(id) || /-generate$/.test(id)) return true;
        if (label.indexOf("generate") !== -1 && (
            label.indexOf("prompt") !== -1 ||
            label.indexOf("briefing") !== -1 ||
            label.indexOf("adventure") !== -1 ||
            label.indexOf("story") !== -1 ||
            label.indexOf("hunt") !== -1 ||
            label.indexOf("case") !== -1 ||
            label.indexOf("tale") !== -1 ||
            label.indexOf("gemini") !== -1 ||
            label.indexOf("claude") !== -1 ||
            label.indexOf("sensei") !== -1
        )) return true;
        return false;
    }

    function ensurePromptLanguageControls() {
        document.querySelectorAll(".game-generator form").forEach(function (form) {
            if (!form || form.querySelector('[name="prompt_language"]')) return;
            const box = document.createElement("div");
            box.className = "prompt-language-field";
            box.setAttribute("data-prompt-language-root", "1");
            box.style.cssText =
                "margin:12px 0 14px;padding:12px 14px;border:1px solid rgba(255,255,255,0.25);background:rgba(0,0,0,0.35);";
            box.innerHTML =
                '<label style="display:block;font-size:13px;color:inherit;">' +
                '<span style="font-weight:bold;letter-spacing:0.04em;text-transform:uppercase;">' +
                "Claude prompt language / Idioma</span><br>" +
                '<select name="prompt_language" style="width:100%;max-width:420px;margin-top:6px;padding:8px;">' +
                '<option value="en" selected>English only</option>' +
                '<option value="es">Spanish only / Solo español</option>' +
                '<option value="both">Both — English + Español</option>' +
                "</select></label>" +
                '<p style="margin:8px 0 0;font-size:11px;line-height:1.4;opacity:0.9;">' +
                "One Generate uses every selection that is not <strong>None</strong>. " +
                "<strong>Random</strong> rolls a concrete pick from that dropdown. " +
                "This control is for Claude’s spoken language — not the nav UI language. " +
                "<strong>English only</strong> keeps the whole GM reply in English." +
                "</p>";
            let placed = false;
            const buttons = form.querySelectorAll("button");
            for (let i = 0; i < buttons.length; i++) {
                if (!isStoryGenerateButton(buttons[i])) continue;
                const row = buttons[i].closest("div") || buttons[i].parentElement;
                if (row && row.parentNode) {
                    row.parentNode.insertBefore(box, row);
                    placed = true;
                    break;
                }
            }
            if (!placed) {
                form.appendChild(box);
            }
        });
    }

    /**
     * One complete Claude paste: story briefing first (with locked Stories
     * choices / resolved Randoms), then rules when needed, then table voice.
     */
    function completeStoryPrompt(form, data, gameHint) {
        const pack = data || {};
        // Sync UI to the server's concrete rolls — never invent new Random picks
        // after generate (that would add cast/hooks that are not in the briefing).
        if (form && pack.rolls) syncFormFromRolls(form, pack.rolls);
        if (form && !pack.rolls) resolveRandomSelects(form);
        let body = (pack.prompt || pack.gm_prompt || pack.text || "").trim();
        const game = (gameHint || pack.game || gameFromForm(form) || "").trim();
        if (form) body = withStorySelections(body, form, pack.rolls);
        body = withTableVoice(body, game);
        // Re-stamp language LAST from the form select so UI Español never
        // overrides an "English only" Claude choice (and vice versa).
        body = withPromptLanguage(body, form, pack.rolls);
        const url = rulesUrlFor(game);
        if (!url || bodyAlreadyHasRules(body)) {
            return Promise.resolve(body);
        }
        return fetch(url)
            .then(function (res) {
                return res.json();
            })
            .then(function (payload) {
                return withPromptLanguage(
                    mergeRulesIntoBody((payload && payload.text) || "", body),
                    form,
                    pack.rolls
                );
            })
            .catch(function () {
                return body;
            });
    }

    function fillStoryResult(form, resultEl, data, gameHint) {
        return completeStoryPrompt(form, data, gameHint).then(function (text) {
            if (resultEl) {
                resultEl.value = text;
                if (resultEl.style && resultEl.style.display === "none") {
                    resultEl.style.display = "block";
                }
            }
            return text;
        });
    }

    function looksLikeFullStoryBriefing(body) {
        const b = String(body || "");
        return (
            b.indexOf("=== RESOLVED STORIES CHOICES") !== -1 ||
            b.indexOf("=== STORY / SESSION BRIEFING") !== -1 ||
            b.indexOf("I am playing as ") !== -1 ||
            b.indexOf("PLAYER CHARACTER (WHO I AM PLAYING") !== -1 ||
            b.indexOf("You are Claude, Game Master") !== -1 ||
            b.indexOf("You are Claude, Game Mother") !== -1 ||
            b.indexOf("You are Gemini, Game Master") !== -1 ||
            b.indexOf("You are Gemini, Game Mother") !== -1 ||
            b.indexOf("MARVEL MULTIVERSE —") !== -1
        );
    }

    function build(root, rulesText) {
        const kind = root.getAttribute("data-gm-kind") || "record";
        const game = root.getAttribute("data-gm-game") || "";
        const title = root.getAttribute("data-gm-title") || "";
        const from = root.getAttribute("data-gm-from") || "text";
        const form = root.closest("form");
        const characterOnly = isCharacterKind(kind);
        let body = "";
        if (from === "form") {
            body = form ? collectForm(form) : "";
        } else if (from === "card") {
            body = collectIncludes(root.closest(".story-item, .session-item") || root);
        } else {
            // Saved story cards / generators: body from .story-body (or source), then form picks.
            body = resolveSource(root);
            const extra = collectIncludes(root.closest(".story-item, .session-item, .game-generator") || root);
            if (extra) body = body ? body + "\n\n" + extra : extra;
            if (form && !characterOnly) body = withStorySelections(body, form);
        }
        if (characterOnly) {
            // Character sheet / chargen: page facts only — never Stories tips or rules packets.
            return wrapPrompt({
                kind: kind,
                game: game,
                title: title,
                body: stripTableVoice(body),
            });
        }
        const rules = (rulesText || "").trim();
        // Story / locked PC choices FIRST — never bury briefing under a long rules packet.
        if (rules && !bodyAlreadyHasRules(body)) {
            body = mergeRulesIntoBody(rules, body);
        }
        // Full session briefings (Marvel etc.) are already Claude-ready — do not wrap in
        // a generic "add this mission to the campaign" shell that hides the PC selection.
        if (looksLikeFullStoryBriefing(body)) {
            return withPromptLanguage(withTableVoice(body, game), form);
        }
        return withPromptLanguage(
            wrapPrompt({ kind: kind, game: game, title: title, body: body }),
            form
        );
    }

    function applyStoryPayload(form, rootOrSource, data) {
        /**
         * After a Stories generate fetch: write ONE complete Claude prompt into the
         * result textarea (rules + briefing + locked selections + table voice).
         * Returns a Promise<string> with that prompt.
         */
        const pack = data || {};
        let sourceSel = "";
        let root = null;
        if (rootOrSource && typeof rootOrSource.getAttribute === "function") {
            root = rootOrSource;
            sourceSel = root.getAttribute("data-gm-source") || "";
        } else if (typeof rootOrSource === "string") {
            sourceSel = rootOrSource;
        }
        const scope = (form && form.closest && form.closest(".game-generator")) || form || document;
        let resultEl = null;
        if (sourceSel && scope && scope.querySelector) {
            resultEl = scope.querySelector(sourceSel);
        }
        const gameHint =
            (root && root.getAttribute && root.getAttribute("data-gm-game")) ||
            gameFromForm(form) ||
            pack.game ||
            "";
        return fillStoryResult(form, resultEl, pack, gameHint);
    }

    function fillPrompt(root, out, status, copied) {
        const kind = root.getAttribute("data-gm-kind") || "";
        const game = root.getAttribute("data-gm-game") || "";
        // Character prompts never pull Stories rules packets or table-voice tips.
        if (isCharacterKind(kind)) {
            out.value = build(root, "");
            out.style.display = "block";
            if (copied) copyText(out.value, status);
            else if (status) status.textContent = "Character prompt ready.";
            return;
        }
        const url = rulesUrlFor(game);
        function done(rules) {
            out.value = build(root, rules);
            out.style.display = "block";
            if (copied) copyText(out.value, status);
            else if (status) status.textContent = "Prompt ready.";
        }
        if (!url) {
            done("");
            return;
        }
        if (status && !copied) status.textContent = "Loading rules…";
        fetch(url)
            .then(function (res) { return res.json(); })
            .then(function (data) { done(data.text || ""); })
            .catch(function () { done(""); });
    }

    function mount(root) {
        if (root.getAttribute("data-gm-ready")) return;
        // Stories generators now expose a single Generate → one complete prompt box.
        // Skip mounting a second GM-prompt UI inside live generators.
        if (root.closest && root.closest(".game-generator") && !root.closest(".story-item, .session-item")) {
            root.setAttribute("data-gm-ready", "skipped-combined");
            root.style.display = "none";
            return;
        }
        root.setAttribute("data-gm-ready", "1");
        root.classList.add("gm-prompt-box");
        const characterOnly = isCharacterKind(root.getAttribute("data-gm-kind") || "");
        root.innerHTML = characterOnly
            ? (
                "<h3>Character prompt for Claude</h3>" +
                "<p>Only the character facts from this page (name, stats, gear, notes). Stories GM tips stay on the Stories page.</p>" +
                '<div class="gm-prompt-actions">' +
                '<button type="button" class="gm-prompt-build">Generate character prompt</button>' +
                '<button type="button" class="gm-prompt-copy">Copy</button>' +
                '<span class="gm-prompt-status"></span>' +
                "</div>" +
                '<textarea class="gm-prompt-out" rows="10" readonly placeholder="Generate, then copy."></textarea>'
            )
            : (
                "<h3>GM prompt for Claude</h3>" +
                "<p>One complete paste for Claude as Game Master — rules (when needed), this record, and standing table voice.</p>" +
                '<div class="gm-prompt-actions">' +
                '<button type="button" class="gm-prompt-build">Generate GM prompt</button>' +
                '<button type="button" class="gm-prompt-copy">Copy</button>' +
                '<span class="gm-prompt-status"></span>' +
                "</div>" +
                '<textarea class="gm-prompt-out" rows="10" readonly placeholder="Generate, then copy."></textarea>'
            );
        const out = root.querySelector(".gm-prompt-out");
        const status = root.querySelector(".gm-prompt-status");
        root.querySelector(".gm-prompt-build").addEventListener("click", function () {
            fillPrompt(root, out, status, false);
        });
        // Always rebuild on Copy so the latest fields are included.
        root.querySelector(".gm-prompt-copy").addEventListener("click", function () {
            fillPrompt(root, out, status, true);
        });
    }

    function init() {
        document.querySelectorAll("[data-gm-prompt]").forEach(mount);
        ensurePromptLanguageControls();
    }

    // Before any Stories Generate handler builds FormData: resolve Random →
    // a concrete option from that same dropdown (None stays omitted).
    document.addEventListener(
        "click",
        function (ev) {
            const btn = ev.target && ev.target.closest ? ev.target.closest("button") : null;
            if (!isStoryGenerateButton(btn)) return;
            const form = btn.closest("form");
            if (!form) return;
            if (!form.closest(".game-generator") && !form.closest("[data-story-generator]")) return;
            ensurePromptLanguageControls();
            resolveRandomSelects(form);
        },
        true
    );

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
    window.TableLedgerGM = {
        wrapPrompt: wrapPrompt,
        collectForm: collectForm,
        build: build,
        withTableVoice: withTableVoice,
        stripTableVoice: stripTableVoice,
        isCharacterKind: isCharacterKind,
        withStorySelections: withStorySelections,
        withPromptLanguage: withPromptLanguage,
        applyStoryPayload: applyStoryPayload,
        completeStoryPrompt: completeStoryPrompt,
        fillStoryResult: fillStoryResult,
        syncFormFromRolls: syncFormFromRolls,
        resolveRandomSelects: resolveRandomSelects,
        ensurePromptLanguageControls: ensurePromptLanguageControls,
        rulesUrlFor: rulesUrlFor,
        TABLE_VOICE: TABLE_VOICE,
        TABLE_VOICE_MARK: TABLE_VOICE_MARK,
        STORY_SELECTIONS_MARK: STORY_SELECTIONS_MARK,
        STORY_SELECTIONS_END: STORY_SELECTIONS_END,
    };
})();

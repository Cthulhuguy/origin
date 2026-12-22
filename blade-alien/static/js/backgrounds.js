(function () {
    var WH_WORLD_KEY = "ttrpgen_wh_world";

    function readWhWorld() {
        try {
            if (window.TTRPGEN_WH_WORLD) return String(window.TTRPGEN_WH_WORLD).toLowerCase();
            return (localStorage.getItem(WH_WORLD_KEY) || "weirdhope").toLowerCase();
        } catch (e) {
            return "weirdhope";
        }
    }

    window.setWeirdHopeWorld = function (world) {
        var w = (world || "weirdhope").toLowerCase();
        if (w.indexOf("eco") >= 0) w = "eco-mofos";
        else w = "weirdhope";
        try {
            localStorage.setItem(WH_WORLD_KEY, w);
        } catch (e) {}
        window.TTRPGEN_WH_WORLD = w;
        return w;
    };

    window.getWeirdHopeWorld = readWhWorld;

    function gameKey(raw) {
        const n = (raw || "all").trim().toLowerCase();
        if (!n || n === "all") return "all";
        if (n.includes("alien")) return "alien";
        if (n.includes("blade runner") || n.includes("bladerunner")) return "bladerunner";
        if (n.includes("corp-borg") || n.includes("corp borg") || n.includes("corpborg")) return "corpborg";
        if (n.includes("cy_borg") || n.includes("cyborg") || n.includes("cy-borg")) return "cyborg";
        if (n.includes("dragonbane")) return "dragonbane";
        if (n.includes("mörk död") || n.includes("mork dod") || n.includes("morkdöd")) return "morkdod";
        if (n.includes("mörk") || n.includes("mork")) return "morkborg";
        if (n.includes("dreamt") || n.includes("dreampt")) return "cthulhudreamt";
        if (n.includes("call of cthulhu") || (n.includes("cthulhu") && !n.includes("dream"))) return "cthulhu";
        if (n.includes("kult") || n.includes("divinity lost")) return "kult";
        if (n.includes("delta green")) return "deltagreen";
        if (n.includes("marvel")) return "marvel";
        if (n.includes("pirate")) return "pirateborg";
        if (n.includes("walking dead")) return "walkingdead";
        if (n.includes("living dead")) return "livingdead";
        if (n.includes("yōkai") || n.includes("yokai")) return "yokai";
        if (n.includes("miami")) return "miami86";
        if (n.includes("vaesen")) return "vaesen";
        if (n.includes("ink ribbon") || n.includes("inkribbon")) return "inkribbon";
        if (n.includes("mothership")) return "mothership";
        if (n.includes("gotham")) return "gotham";
        if (n.includes("hellspawn")) return "hellspawn";
        if (n.includes("kokot")) return "kokotona";
        if (n.includes("torque")) return "torqueborg";
        if (n.includes("twilight")) return "twilightsword";
        if (n.includes("ronin")) return "ronin";
        if (n.includes("frontier")) return "frontierscum";
        if (
            n.includes("weirdhope") ||
            n.includes("weird hope") ||
            n.includes("islands of") ||
            n.includes("island of") ||
            n.includes("eco-mofos") ||
            n.includes("eco mofos") ||
            n.includes("ecomofos")
        ) {
            var world = readWhWorld();
            // Bare eco label (not the combined ledger name) forces Eco art
            if (
                world.indexOf("eco") >= 0 ||
                ((n.includes("eco") && !n.includes("weirdhope") && !n.includes("weird hope") && !n.includes("island")))
            ) {
                return "ecomofos";
            }
            return "weirdhope";
        }
        if (n.includes("psycho")) return "psychokilla";
        if (n.includes("voidbirth") || n.includes("void birth")) return "voidbirth";
        return "default";
    }

    function pageFolder() {
        const bg = document.getElementById("dynamic-bg");
        return (bg && bg.dataset.page) || "Home";
    }

    window.applyPageBackground = function (cleanName) {
        const bgDiv = document.getElementById("dynamic-bg");
        if (!bgDiv) return;
        const key = gameKey(cleanName);
        bgDiv.className = "bg-" + key;
        // Clear any prior photo overlay so CSS theme gradients show.
        bgDiv.style.backgroundImage = "";
        if (key === "all") {
            bgDiv.style.backgroundImage = "none";
            return;
        }
        const page = pageFolder();
        var world = "";
        if (key === "weirdhope" || key === "ecomofos") {
            world = key === "ecomofos" ? "eco-mofos" : "weirdhope";
        }
        var url =
            "/backgrounds/resolve?game=" +
            encodeURIComponent(cleanName || "") +
            "&page=" +
            encodeURIComponent(page);
        if (world) url += "&world=" + encodeURIComponent(world);
        // Only use the server resolve API. Do NOT probe dozens of image paths —
        // static/Backgrounds is omitted from Cursor publish and those probes
        // flooded the console with 404s (morkborg_bg.png, default_bg.svg, …).
        fetch(url)
            .then(function (res) {
                return res.json();
            })
            .then(function (data) {
                if (data && data.url) {
                    bgDiv.style.backgroundImage = "url('" + data.url + "')";
                }
            })
            .catch(function () {
                /* keep CSS gradient fallback */
            });
    };

    window.updateHomeBackground = window.applyPageBackground;
    window.updateCharacterBackground = window.applyPageBackground;
    window.updateSessionBackground = window.applyPageBackground;
    window.updateStoriesBackground = window.applyPageBackground;
    window.updateMediaBackground = window.applyPageBackground;
    window.updateSheetBackground = window.applyPageBackground;
})();

import { app } from "../../scripts/app.js";

// Seuls les blocs branchés sur ce compositeur participent à une action.
const composerType = "APComposerV1";
const blocks = new Map([
    ["AP_ESPECE", "APEspeceV1"],
    ["AP_IDENTITE", "APIdentiteV1"],
    ["AP_MORPHO", "APMorphologieV1"],
    ["AP_COSTUME", "APCostumeV1"],
    ["AP_SCENE", "APSceneV1"],
]);
const definitions = new Map();
const previous = new WeakMap();
const installed = new WeakSet();
const libre = "— Libre —";
const random = "Au hasard";
const lockKey = "atelier_cadenas";
const humanTraits = new Map([
    ["oreilles","Humaines"], ["cornes","Sans cornes"], ["ailes","Sans ailes"],
    ["surface","Peau humaine"], ["dents","Humaines"],
]);

function notice(detail) {
    if (app.extensionManager?.toast?.add) {
        app.extensionManager.toast.add({ severity: "info", summary: "Atelier Personnages", detail, life: 4800 });
    } else {
        window.alert(detail);
    }
}

function connected(composer) {
    const nodes = [];
    for (const [inputType, expected] of blocks) {
        const index = composer.inputs.findIndex(port => port.type === inputType);
        let n = index < 0 ? null : composer.getInputNode(index);
        const visited = new Set();
        while (n?.type === "Reroute" && !visited.has(n)) {
            visited.add(n);
            n = n.getInputNode(0);
        }
        if ((n?.comfyClass ?? n?.type) !== expected) {
            throw new Error("Reliez les cinq blocs Atelier directement au compositeur avant de modifier la fiche.");
        }
        nodes.push(n);
    }
    return [...nodes, composer];
}

function fields(nodes) {
    const all = [];
    for (const node of nodes) {
        const schema = definitions.get(node.comfyClass ?? node.type) ?? {};
        for (const widget of node.widgets ?? []) {
            const name = widget.name;
            if (name === "format local") continue;
            const info = schema[name];
            const choices = Array.isArray(info?.[0]) ? info[0]
                : info?.[1]?.options ?? widget.options?.values;
            let kind;
            if (name === "tirage" || name === "âge") kind = "number";
            else if (name === "control_after_generate") kind = "mode";
            else if (Array.isArray(choices) && choices.includes(libre)) kind = "choice";
            else if (info?.[0] === "STRING" || ["text", "customtext", "string"].includes(widget.type)) kind = "text";
            else continue;
            const wired = node.inputs?.some(i => i.name === name && i.link != null);
            all.push({ node, widget, name, kind, choices, wired, value: widget.value });
        }
    }
    const count = kind => all.filter(f => f.kind === kind).length;
    if (count("choice") < 45 || count("number") !== 2 || count("text") < 10)
        throw new Error("Fiche incomplète. Rechargez le workflow avec les six nœuds Atelier à jour.");
    return all;
}

function pick(list) {
    return list[Math.floor(Math.random() * list.length)];
}

function lockedNames(composer, list) {
    const raw = composer.properties?.[lockKey];
    const saved = new Set(Array.isArray(raw) ? raw : []);
    return new Set(list.filter(f => f.node !== composer && saved.has(f.name)).map(f => f.name));
}

function saveLocks(composer, list, selected) {
    const names = list.filter(f => f.node !== composer && selected.has(f.name)).map(f => f.name);
    const old = lockedNames(composer, list);
    if (old.size === names.length && names.every(n => old.has(n))) return;
    const graph = composer.graph;
    graph.beforeChange?.();
    try {
        composer.properties ??= {};
        if (names.length) composer.properties[lockKey] = names;
        else delete composer.properties[lockKey];
    } finally {
        graph.afterChange?.();
        graph.setDirtyCanvas?.(true, true);
    }
}

function valuesFor(list, shuffle, locks) {
    const result = new Map();
    const fixedSeed = list.some(f => locks.has(f.name) &&
        ((f.kind === "choice" && f.value === random) || (f.name === "âge" && f.value === 0)));
    // Résoudre les choix dépendants après le type, le genre et l’âge.
    const current = name => result.get(name) ?? list.find(f => f.name === name)?.value;
    const order = ["type","genre","âge"];
    const priority = f => order.includes(f.name) ? order.indexOf(f.name) : order.length;
    const ordered = [...list].sort((a,b) => priority(a)-priority(b));
    for (const field of ordered) {
        if (locks.has(field.name) || field.wired || (field.name === "tirage" && fixedSeed)) continue;
        let value;
        switch (field.kind) {
            case "choice": {
                if (!shuffle) { value = libre; break; }
                let choices = field.choices.filter(x => x !== libre && x !== random);
                if (field.name === "style" && current("âge") < 18)
                    choices = choices.filter(x => !x.startsWith("Pin-Up"));
                if (field.name === "coupe" && locks.has("cheveux") && current("cheveux") !== libre)
                    choices = choices.filter(x => x !== "Crâne rasé");
                if (current("type") === "Humain" && humanTraits.has(field.name))
                    value = humanTraits.get(field.name);
                else if (field.name === "pilosité" && (current("genre") === "Femme" || current("âge") < 18))
                    value = "Sans barbe";
                else if (["dessus","bas"].includes(field.name) && locks.has("tenue") && current("tenue") === "Selon l’époque")
                    value = libre;
                else value = pick(choices);
                break;
            }
            case "number":
                value = !shuffle ? 0 : field.name === "âge" ? 18 + Math.floor(Math.random() * 63)
                    : 1 + Math.floor(Math.random() * 2147483647);
                break;
            case "mode": value = "fixed"; break;
            default: value = "";
        }
        result.set(field.name, value);
    }
    return result;
}

function write(field, value) {
    const {node, widget, name} = field;
    const old = widget.value;
    if (old === value) return;
    widget.value = value;
    if (widget.inputEl && widget.inputEl.value !== String(value))
        widget.inputEl.value = String(value);
    widget.callback?.(value, app.canvas, node, app.canvas?.graph_mouse, undefined);
    node.onWidgetChanged?.(name, value, old, widget);
}

function update(composer, action) {
    try {
        const nodes = connected(composer);
        const list = fields(nodes);
        const saved = previous.get(composer);
        if (action === "undo" && (!saved || nodes.some((n, i) => n !== saved.nodes[i]))) {
            notice("Aucune action à annuler sur cette fiche.");
            return;
        }
        const locks = lockedNames(composer, list);
        if (action !== "undo" && list.every(f => f.node === composer || f.wired || locks.has(f.name))) {
            notice("Tous les paramètres sont protégés. Ouvrez les cadenas pour en libérer.");
            return;
        }
        const next = action === "undo" ? saved.values : valuesFor(list, action === "shuffle", locks);
        const changed = list.filter(f => !locks.has(f.name) && !f.wired && next.has(f.name) && f.value !== next.get(f.name));
        if (!changed.length) {
            notice("Aucune valeur à modifier parmi les paramètres non verrouillés.");
            return;
        }
        const current = new Map(changed.map(f => [f.name, f.value]));
        const graph = composer.graph;
        graph.beforeChange?.();
        try {
            for (const f of changed) write(f, next.get(f.name));
            if (action === "undo") previous.delete(composer);
            else previous.set(composer, { nodes, values: current });
        } catch (e) {
            for (const f of changed) write(f, f.value);
            throw e;
        } finally {
            for (const n of nodes) n.setDirtyCanvas?.(true, true);
            graph.afterChange?.();
            graph.setDirtyCanvas?.(true, true);
        }
    } catch (error) {
        notice(error.message);
    }
}

function destinations(node, seen = new Set()) {
    if (seen.has(node)) return [];
    seen.add(node);
    const targets = node.getOutputNodes?.(0) ?? (node.outputs?.[0]?.links ?? []).map(id => {
        const link = node.graph.getLink?.(id) ?? node.graph.links?.[id];
        return link && node.graph.getNodeById(link.target_id);
    });
    return targets.filter(Boolean).flatMap(n => n.type === "Reroute" ? destinations(n, seen) : [n]);
}

const nodeType = n => n.comfyClass ?? n.type;
const engines = ["GeminiNanoBanana3", "OpenAIGPTImageNodeV2", "ByteDanceSeedreamNodeV3"];
const matches = (name, key) => name === key || name?.endsWith("." + key);

function fieldOf(node, key) {
    const widget = node.widgets?.find(w => matches(w.name, key));
    if (!widget) throw Error("Champ « " + key + " » absent. Vérifiez le mode du moteur.");
    if (node.inputs?.some(i => matches(i.name, key) && i.link != null))
        throw Error("Le champ « " + key + " » est piloté par un câble.");
    return {node, widget, name:widget.name, value:widget.value};
}

function formatChanges(api, ratio, w, h) {
    const field = key => fieldOf(api, key);
    const options = f => {
        const values = f.widget.options?.values;
        return typeof values === "function" ? values.call(f.widget) : values;
    };
    const unsupported = "Ce moteur ne propose pas ce format dans le mode actuel. Réglages conservés.";
    if (api.inputs?.some(i => matches(i.name, "mask") && i.link != null))
        throw Error("Un masque est connecté. Vérifiez le format de l’image de référence.");
    if (nodeType(api) === "GeminiNanoBanana3") {
        if (!/^[1248]K$/i.test(field("resolution").value))
            throw Error("Sur Nano Banana, choisissez une résolution de 1K à 8K avant d’appliquer le ratio.");
        const aspect = field("aspect_ratio");
        if (!options(aspect)?.includes(ratio)) throw Error(unsupported);
        return [[aspect, ratio]];
    }
    if (nodeType(api) === "ByteDanceSeedreamNodeV3") {
        const preset = field("size_preset");
        const level = String(preset.value).match(/^\(\d+K\)/)?.[0];
        const size = level && options(preset)?.find(v => v.startsWith(level) && v.endsWith("(" + ratio + ")"));
        if (!size) throw Error(unsupported);
        return [[preset, size]];
    }
    const size = field("size");
    const pixels = w + "x" + h;
    if (options(size)?.includes(pixels)) return [[size, pixels]];
    if (!options(size)?.includes("Custom") || Math.min(w,h)<480 || Math.max(w,h)>3840 ||
        w%16 || h%16 || Math.max(w,h)>3*Math.min(w,h) || w*h<655360 || w*h>8294400)
        throw Error(unsupported);
    return [[size, "Custom"], [field("custom_width"), w], [field("custom_height"), h]];
}

function applyFormat(scene) {
    try {
        const label = fieldOf(scene, "format local").value;
        const dims = /(\d+)\s*×\s*(\d+)$/.exec(label);
        if (!dims) throw Error("Choisissez un format dans le bloc 05.");
        const ratio = label.match(/\d+:\d+/)?.[0] ?? "1:1";
        const apis = new Set(destinations(scene).filter(n => nodeType(n) === composerType)
            .flatMap(n => destinations(n)).filter(n => engines.includes(nodeType(n))));
        if (apis.size !== 1) throw Error(apis.size ?
            "Plusieurs API reliées. Réglez chaque moteur séparément." :
            "En local, le format s’applique directement. Pour une API, reliez le prompt de 06 à Nano Banana 3, GPT Image ou Seedream.");
        const [api] = apis;
        const updates = formatChanges(api, ratio, Number(dims[1]), Number(dims[2]));
        const graph = scene.graph;
        graph.beforeChange?.();
        try {
            for (const [f, value] of updates) write(f, value);
            if (updates.some(([f, v]) => f.widget.value !== v)) throw Error("Format refusé par le moteur.");
        } catch (err) {
            for (const [f] of updates) write(f, f.value);
            throw err;
        } finally {
            graph.afterChange?.();
            api.setDirtyCanvas?.(true, true);
        }
        notice("Format " + ratio + " appliqué. Vérifiez la taille et le coût avant d’exécuter.");
    } catch (err) { notice(err.message); }
}

function showLocks(composer) {
    const nodes = connected(composer);
    const list = fields(nodes).filter(f => f.node !== composer);
    const selected = lockedNames(composer, list);
    const dialog = document.createElement("dialog");
    dialog.className = "ap-locks";
    dialog.setAttribute("aria-label", "Cadenas du personnage");
    const add = (parent, tag, text = "", cls = "") => {
        const el = document.createElement(tag);
        el.className = cls;
        el.textContent = text;
        parent.append(el);
        return el;
    };
    function button(parent, label, handler, cls) {
        const el = add(parent, "button", label, cls);
        el.type = "button";
        el.addEventListener("click", handler);
        return el;
    }
    add(dialog, "style", `
        dialog.ap-locks { margin:auto; padding:0; width:min(940px,94vw); max-height:90vh;
          color:#f1eef8; color-scheme:dark; font:14px/1.4 system-ui,sans-serif;
          background:#1e1d25; border:1px solid #575260; border-radius:16px;
          box-shadow:0 18px 75px #0009; overflow:hidden }
        dialog.ap-locks[open] { display:flex; flex-direction:column }
        .ap-locks::backdrop {background:#080810ae}
        .ap-locks * { box-sizing:border-box }
        .ap-locks .bar {display:flex; align-items:center; gap:8px; flex-wrap:wrap}
        .ap-locks .top,.ap-locks .bottom {padding:16px 22px; background:#27252f}
        .ap-locks h2 {margin:0; font-size:20px; font-weight:650}
        .ap-locks h3 {margin:0; font-size:15px; font-weight:600; color:#c9b9f2}
        .ap-locks p {margin:6px 0 13px; color:#cbc6d7; font-size:13px}
        .ap-locks button {cursor:pointer; border:1px solid #504d5c; background:#332f3d;
          color:inherit; padding:7px 12px; border-radius:8px; font:inherit; line-height:1.4}
        .ap-locks button:hover {background:#443d54; border-color:#b69be5}
        .ap-locks button:focus-visible {outline:2px solid #edd399; outline-offset:1px}
        .ap-locks .body {overflow:auto; padding:0 22px 20px; overscroll-behavior:contain}
        .ap-locks .grid {display:grid; grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr)); gap:6px}
        .ap-locks .section {margin:18px 0 8px; justify-content:space-between}
        .ap-locks .section button {background:transparent; font-size:12px; padding:4px 9px}
        .ap-locks .field {display:grid; grid-template-columns:24px minmax(0,1fr); text-align:left;
          align-items:center; gap:8px; padding:7px 10px; background:#292833; border-color:#3a3846}
        .ap-locks .field:hover {border-color:#b69be5}
        .ap-locks .field[aria-pressed=true] {border-color:#66c7b3; background:#173c38}
        .ap-locks .field:disabled {opacity:.65; cursor:default}
        .ap-locks .field small,.ap-locks .field strong {display:block; overflow:hidden;
          white-space:nowrap; text-overflow:ellipsis}
        .ap-locks .field small {font-size:12px; color:#c2bbd1}
        .ap-locks .field strong {font-size:14px; font-weight:550}
        .ap-locks .count {color:#86e3cd; margin-right:auto; font-variant-numeric:tabular-nums}
        .ap-locks .primary {background:#89dfca; border-color:#89dfca; color:#112d28; font-weight:650}
        .ap-locks .primary:hover {background:#abf3e3}
        .ap-locks .muted {font-size:12px; color:#c2bbd1; margin-left:auto}
    `);
    const top = add(dialog, "div", "", "top");
    add(top, "h2", "Cadenas du personnage");
    add(top, "p", "Fermez un cadenas pour garder la valeur affichée lors des tirages et des remises à zéro. Les textes non protégés seront effacés.");
    const actions = add(top, "div", "", "bar");
    const body = add(dialog, "div", "", "body");
    const footer = add(dialog, "div", "", "bar bottom");
    const count = add(footer, "span", "", "count");
    count.setAttribute("aria-live","polite");
    const rows = [], groups = [];
    const editable = list.filter(f => !f.wired);
    function refresh() {
        for (const {name, el, icon} of rows) {
            const locked = selected.has(name);
            el.setAttribute("aria-pressed", String(locked));
            icon.textContent = locked ? "🔒" : "🔓";
        }
        for (const {fields, toggle} of groups)
            toggle.textContent = fields.every(f => selected.has(f.name)) ? "Déverrouiller le bloc" : "Verrouiller le bloc";
        const n = editable.filter(f => selected.has(f.name)).length;
        count.textContent = n + " / " + editable.length + " verrouillés";
    }
    function mark(fields, lock) {
        for (const f of fields) {
            if (lock) selected.add(f.name);
            else selected.delete(f.name);
        }
        refresh();
    }
    button(actions, "Garder type et genre", () => mark(editable.filter(f => ["type","genre"].includes(f.name)), true));
    button(actions, "Tout verrouiller", () => mark(editable, true));
    button(actions, "Tout déverrouiller", () => mark(editable, false));
    add(actions, "span", "Format et moteur préservés", "muted");
    const titles = ["01   Espèce et attributs","02   Identité et visage","03   Morphologie",
        "04   Époque et vestiaire","05   Style et mise en scène"];
    nodes.slice(0,5).forEach((node, i) => {
        const section = add(body, "div", "", "bar section");
        add(section, "h3", titles[i]);
        const group = editable.filter(f => f.node === node);
        const toggle = button(section, "", () => mark(group, !group.every(f => selected.has(f.name))));
        toggle.disabled = !group.length;
        groups.push({fields:group, toggle});
        const grid = add(body, "div", "", "grid");
        for (const f of list.filter(f => f.node === node)) {
            const name = f.name;
            const el = button(grid, "", () => mark([f], !selected.has(name)), "field");
            const icon = add(el, "span", "🔗");
            icon.setAttribute("aria-hidden","true");
            const detail = add(el, "span");
            const label = name[0].toUpperCase() + name.slice(1);
            const value = f.wired ? "Piloté par câble" : f.value === "" ? "Texte vide" :
                name === "âge" && f.value === 0 ? "0 · Âge aléatoire" : String(f.value);
            add(detail, "small", label);
            add(detail, "strong", value);
            el.title = label + " · " + value;
            el.disabled = !!f.wired;
            if (!f.wired) rows.push({name,el,icon});
        }
    });
    function confirm(draw) {
        try {
            if (connected(composer).some((n,i) => nodes[i] !== n)) throw Error("La fiche a changé. Rouvrez les cadenas.");
            saveLocks(composer, list, selected);
            dialog.close();
            if (draw) update(composer,"shuffle");
            else notice(count.textContent + ". Les cadenas seront enregistrés avec le workflow.");
        } catch (error) { notice(error.message); }
    }
    button(footer, "Annuler", () => dialog.close());
    button(footer, "Valider", () => confirm(false));
    button(footer, "Valider et tirer au hasard", () => confirm(true), "primary");
    refresh();
    dialog.addEventListener("close", () => dialog.remove(), {once:true});
    dialog.addEventListener("keydown", event => event.stopPropagation());
    document.body.append(dialog);
    try { dialog.showModal(); } catch (err) { dialog.remove(); throw err; }
}

function setup(node) {
    if (installed.has(node)) return;
    if (nodeType(node) === "APSceneV1") {
        installed.add(node);
        const button = node.addWidget("button", "Appliquer le format à l’API", null,
            () => applyFormat(node), {serialize:false});
        button.serialize = false;
        return;
    }
    if (nodeType(node) !== composerType) return;
    installed.add(node);
    const locks = node.addWidget("button", "🔒 Gérer les cadenas", null, () => {
        try { showLocks(node); } catch (err) { notice(err.message); }
    }, {serialize:false});
    locks.serialize = false;
    for (const [label, action] of [
        ["Remettre à zéro sauf cadenas", "reset"],
        ["Tirer au hasard sauf cadenas", "shuffle"],
        ["Annuler la dernière action", "undo"],
    ]) {
        const button = node.addWidget("button", label, null, () => update(node, action), { serialize: false });
        button.serialize = false;
    }
}

app.registerExtension({
    name: "Atelier.Personnages.Actions",
    beforeRegisterNodeDef(nodeType, data) {
        if (data.name === composerType || [...blocks.values()].includes(data.name))
            definitions.set(data.name, data.input?.required ?? {});
    },
    nodeCreated: setup,
    loadedGraphNode: setup,
});

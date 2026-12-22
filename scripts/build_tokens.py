"""Build Luvion tokens (DTCG JSON + CSS) from the Figma export in tokens/figma-export.json.

Run: python scripts/build_tokens.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "tokens" / "figma-export.json"
data = json.loads(SRC.read_text(encoding="utf-8-sig"))["result"]

HUES = ["blue", "violet", "lime", "mint", "coral", "amber", "mono"]
ROLES = ["base", "light", "deep", "glow", "on", "pair", "soft-16", "soft-32",
         "rim", "halo", "ember", "msg-from", "msg-to"]


def coll(name):
    return next(c for c in data["collections"] if c["name"] == name)["items"]


def css_color(h):
    h = h.lstrip("#")
    if len(h) == 6:
        return "#" + h.lower()
    r, g, b, a = (int(h[i:i + 2], 16) for i in (0, 2, 4, 6))
    return f"rgb({r} {g} {b} / {round(a / 255, 3)})"


def set_path(tree, path, value):
    node = tree
    for p in path[:-1]:
        node = node.setdefault(p, {})
    node[path[-1]] = value


tokens = {"$description": "Luvion by Tonya Vankevich – universal dark mobile design system. Generated from Figma."}
css_root, css_hues = [], {h: [] for h in HUES}

# Core: colours, radius, space
for it in coll("Luvion / Core"):
    path = it["name"].split("/")
    var = "--lv-" + "-".join(path)
    if it["type"] == "COLOR":
        set_path(tokens, ["color"] + path, {"$type": "color", "$value": it["value"]})
        css_root.append(f"  {var}: {css_color(it['value'])};")
    else:
        group = "radius" if path[0] == "radius" else "space"
        set_path(tokens, [group, path[1]], {"$type": "dimension", "$value": f"{it['value']}px"})
        css_root.append(f"  {var}: {it['value']}px;")

# Palette: every hue × role
pal = {it["name"]: it["value"] for it in coll("Luvion / Accent Palette")}
for h in HUES:
    for r in ROLES:
        v = pal.get(f"{h}/{r}")
        if v is None:
            continue
        set_path(tokens, ["palette", h, r], {"$type": "color", "$value": v})
        css_hues[h].append(f"  --lv-accent-{r}: {css_color(v)};")

# Theme: accent/* aliases the active hue (default blue)
for r in ROLES:
    set_path(tokens, ["color", "accent", r], {"$type": "color", "$value": "{palette.blue." + r + "}",
                                               "$description": "Swap the hue by pointing accent/* at another palette."})

# Typography
for t in data["text"]:
    lh = t["lineHeight"]
    line = "normal" if lh.get("unit") == "AUTO" else (f"{round(lh['value'])}%" if lh["unit"] == "PERCENT" else f"{lh['value']}px")
    ls = t["letterSpacing"]
    track = f"{round(ls['value'], 2)}px" if ls["unit"] == "PIXELS" else f"{round(ls['value'], 2)}%"
    weight = {"Regular": 400, "Medium": 500, "SemiBold": 600, "Semi Bold": 600, "Bold": 700}.get(t["style"], 400)
    val = {"fontFamily": t["family"], "fontWeight": weight, "fontSize": f"{t['size']}px",
           "lineHeight": line, "letterSpacing": track}
    entry = {"$type": "typography", "$value": val}
    if t.get("description"):
        entry["$description"] = t["description"]
    set_path(tokens, ["typography"] + t["name"].lower().split("/"), entry)
    key = "-".join(t["name"].lower().split("/"))
    lh_css = str(round(float(line.rstrip('%')) / 100, 2)) if line.endswith('%') else line
    css_root.append(f"  --lv-font-{key}: {weight} {t['size']}px/{lh_css} '{t['family']}', sans-serif;")
    css_root.append(f"  --lv-tracking-{key}: {track};")

# Effects (Figma native glass, shadows, glows).
# In Figma the glow colours are stored as the blue palette values. Map them back to accent/* roles so the
# tokens and the CSS follow the active hue: an exact blue role match becomes a reference.
blue = {pal[f"blue/{r}"].upper(): r for r in ROLES if f"blue/{r}" in pal}
blue_rgb = {v[:7]: r for v, r in blue.items() if len(v) == 7}


def effect_color(c):
    if not c:
        return c, None
    c = c.upper()
    if c.startswith("#FFFFFF") or c.startswith("#000000"):
        return c, None
    if c in blue:
        return "{color.accent." + blue[c] + "}", (blue[c], 1)
    if c[:7] in blue_rgb and len(c) == 9:
        return {"color": "{color.accent." + blue_rgb[c[:7]] + "}", "alpha": round(int(c[7:], 16) / 255, 2)}, \
            (blue_rgb[c[:7]], round(int(c[7:], 16) / 255, 2))
    return c, None


css_fx = []
for e in data["effects"]:
    layers, shadows = [], []
    for x in e["effects"]:
        x = {k: v for k, v in x.items() if v is not None}
        col, ref = effect_color(x.get("color"))
        if "color" in x:
            x["color"] = col
        layers.append(x)
        if x["type"] in ("DROP_SHADOW", "INNER_SHADOW"):
            if ref:
                css_col = f"color-mix(in srgb, var(--lv-accent-{ref[0]}) {round(ref[1] * 100)}%, transparent)"
            else:
                css_col = css_color(e and x["color"])
            inset = "inset " if x["type"] == "INNER_SHADOW" else ""
            shadows.append(f"{inset}{x['offset']['x']}px {x['offset']['y']}px {x['radius']}px {x.get('spread', 0)}px {css_col}")
    key = e["name"].lower().replace(" + ", "-").replace(" ", "-").split("/")
    entry = {"$type": "figma-effect", "$value": layers}
    if e.get("description"):
        entry["$description"] = e["description"]
    set_path(tokens, ["effect"] + key, entry)
    if shadows:
        css_fx.append(f"  --lv-shadow-{'-'.join(key)}: {', '.join(shadows)};")

(ROOT / "tokens" / "luvion.tokens.json").write_text(json.dumps(tokens, indent=2, ensure_ascii=False), encoding="utf-8")

css = ["/* Luvion by Tonya Vankevich – tokens. Generated by scripts/build_tokens.py, do not edit by hand. */",
       "/* Theme: set data-hue on <html> (blue is the default). Glass: backdrop-filter approximates the Figma GLASS effect. */",
       ":root, [data-hue=\"blue\"] {", *css_root, *css_hues["blue"],
       "  --lv-glass: blur(16px) saturate(140%);", "  --lv-glass-frost: blur(42px) saturate(140%);",
       "  --lv-spring: cubic-bezier(0.34, 1.36, 0.64, 1);", "  --lv-case-overline: uppercase;", "}"]
for h in HUES:
    if h == "blue":
        continue
    css += [f"[data-hue=\"{h}\"] {{", *css_hues[h], "}"]
css += ["/* Effects: shadows and glows follow the active hue through accent/*. Declared on every hue scope so they",
        "   resolve against that scope's accent. Combine with backdrop-filter for glass. */",
        ":root, [data-hue] {", *css_fx, "}"]
css += [
    "",
    "/* Patterns (docs/patterns.md). All of them follow the active hue. */",
    "/* Glass surfaces (rule C3): fill + backdrop blur + the 1 px hairline edge, as the Figma Glass effect draws it. */",
    ".lv-glass { background: var(--lv-glass-06); -webkit-backdrop-filter: var(--lv-glass); backdrop-filter: var(--lv-glass); box-shadow: inset 0 0 0 1px var(--lv-stroke-hairline); }",
    ".lv-glass[data-fill=\"04\"] { background: var(--lv-glass-04); } .lv-glass[data-fill=\"10\"] { background: var(--lv-glass-10); }",
    ".lv-glass-frost { background: var(--lv-glass-10); -webkit-backdrop-filter: var(--lv-glass-frost); backdrop-filter: var(--lv-glass-frost); box-shadow: inset 0 0 0 1px var(--lv-stroke-hairline); }",
    "/* Plasma background: Background/Plasma, Phase=1. Markup: <div class=\"lv-plasma\" data-position=\"bottom|top\"><i></i><i></i><i></i><i></i></div>,",
    "   first child of a position:relative 393×852 screen. Four ellipses as in the spec; CSS blur = Figma layer blur / 2. */",
    ".lv-plasma { position: absolute; inset: 0; overflow: hidden; background: var(--lv-bg-base); pointer-events: none; }",
    ".lv-plasma > i { position: absolute; border-radius: 50%; }",
    ".lv-plasma > i:nth-child(1) { left: -60.5px; top: 600px; width: 520px; height: 380px; background: var(--lv-accent-deep); opacity: .8; filter: blur(60px); }",
    ".lv-plasma > i:nth-child(2) { left: -120.9px; top: 690px; width: 630px; height: 280px; background: var(--lv-accent-glow); opacity: .5; filter: blur(55px); }",
    ".lv-plasma > i:nth-child(3) { left: 151.2px; top: 760px; width: 300px; height: 170px; background: var(--lv-accent-light); opacity: .2; filter: blur(45px); }",
    ".lv-plasma > i:nth-child(4) { left: 231.8px; top: 790px; width: 170px; height: 110px; background: var(--lv-accent-pair); opacity: .1; filter: blur(40px); }",
    ".lv-plasma[data-position=\"top\"] { transform: scaleY(-1); }",
    "/* Soft accent glow behind a Gauge: 220 circle, layer blur 70, 20 %. */",
    ".lv-glow { position: absolute; width: 220px; height: 220px; border-radius: 50%; background: var(--lv-accent-base); opacity: .2; filter: blur(70px); pointer-events: none; }",
    "/* Shades over photos and the fade under a floating tab bar, all in bg/base. */",
    ".lv-shade-hero { position: absolute; inset: 0; background: linear-gradient(to bottom, rgb(7 7 8 / .5) 0%, rgb(7 7 8 / 0) 25%, rgb(7 7 8 / .2) 70%, var(--lv-bg-base) 100%); }",
    ".lv-shade-card { position: absolute; inset: 0; background: linear-gradient(to right, rgb(7 7 8 / .85) 0%, rgb(7 7 8 / .2) 60%, rgb(7 7 8 / 0) 100%); }",
    ".lv-fade-bottom { position: absolute; left: 0; right: 0; bottom: 0; height: 150px; pointer-events: none;",
    "  background: linear-gradient(to bottom, rgb(7 7 8 / 0) 0%, rgb(7 7 8 / .92) 55%, var(--lv-bg-base) 100%); }",
    ".lv-overline { text-transform: var(--lv-case-overline); }",
]
(ROOT / "tokens" / "luvion.css").write_text("\n".join(css) + "\n", encoding="utf-8")

n_colors = sum(1 for _ in coll("Luvion / Core")) + len(pal)
print(f"tokens: {n_colors} core+palette values, {len(data['text'])} text styles, {len(data['effects'])} effects, {len(HUES)} hues")

"""Generates brand/tokens.css and brand/tokens.json from the ApeX palette defined below.

The platform uses the SAME brand as the existing ApeX (docs/brand/README.md and ApeX-Brandbook-v1.0.pdf): carbon
background, graphite surfaces, orange reserved for action, amber for progress, Space Grotesk titles.
This script is the single source of the tokens; it also VERIFIES the WCAG 2.2 contrast of every text pair
(>= 4.5:1) and of every non-text pair (>= 3:1) and fails otherwise.

Usage: python3 scripts/gen_tokens.py
"""
import json
from pathlib import Path

OUT = str(Path(__file__).resolve().parent.parent / "brand") + "/"

# --- Official ApeX palette (brand book v1.0) and the neutrals/tints derived for the platform ---
scale = {
    "brand": {
        "carbon": "#020202",      # Carbono Profundo: main background
        "graphite-1": "#0A0A0A",  # Grafite de Interface I: cards and panels
        "graphite-2": "#171717",  # Grafite de Interface II: dividers, borders, hover
        "orange": "#FF6B00",      # Laranja Eletrico: action only
        "amber": "#F59E0B",       # Ambar de Transicao: intermediate progress, soft alerts
        "white": "#FFFFFF",       # Branco Puro
        "red": "#E5484D",         # Vermelho de Alerta
    },
    "orange": {"100": "#FFE8D4", "300": "#FFA24D", "500": "#FF6B00", "700": "#B84700", "950": "#2A1400"},
    # Categorical chart colours for the DARK theme (max 5 series). Measured in the brand tooling: worst CIE76 distance between any
    # pair under normal/protan/deutan/tritan vision is 33.1 with 4 series and 23.1 with 5. The LIGHT variant is not defined yet.
    "chart-dark": {"1": "#FF6B00", "2": "#FFFFFF", "3": "#3DD68C", "4": "#B07CFF", "5": "#FF7AB6"},
    "neutral": {"0": "#FFFFFF", "50": "#F4F4F4", "100": "#ECECEC", "200": "#D8D8D8", "300": "#B8B8B8", "400": "#9A9A9A",
                "500": "#5B5B5B", "700": "#3A3A3A", "900": "#171717", "950": "#020202"},
}

# Light and dark roles (same keys). Dark is the brand default; light keeps orange as the action colour.
light = dict(bg="#F4F4F4", surface="#FFFFFF", surface_2="#ECECEC", fg="#020202", fg_2="#5B5B5B", line="#D8D8D8", line_strong="#B8B8B8",
             primary="#FF6B00", on_primary="#020202", primary_soft="#FFE8D4", accent_text="#A84300",
             progress="#A94C07", progress_bg="#FFF1D6",
             ok="#A84300", ok_bg="#FFE8D4", warn="#A94C07", warn_bg="#FFF1D6", bad="#C0353A", bad_bg="#FDECEA",
             focus="#020202", logo="#FF6B00", logo_bar="#F59E0B")
dark = dict(bg="#020202", surface="#0A0A0A", surface_2="#171717", fg="#FFFFFF", fg_2="#9A9A9A", line="#171717", line_strong="#3A3A3A",
            primary="#FF6B00", on_primary="#020202", primary_soft="#2A1400", accent_text="#FF6B00",
            progress="#F59E0B", progress_bg="#2B1D04",
            ok="#FF6B00", ok_bg="#2A1400", warn="#F59E0B", warn_bg="#2B1D04", bad="#E5484D", bad_bg="#230E0F",
            focus="#FF6B00", logo="#FF6B00", logo_bar="#F59E0B")
assert light.keys() == dark.keys()
kebab = lambda k: k.replace("_", "-")


# --- WCAG 2.2 contrast ---
def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(hexv):
    h = hexv.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# (foreground role, background role, minimum). Text pairs need 4.5; non-text (focus ring, boundaries) 3.0.
TEXT_PAIRS = [("fg", "bg"), ("fg", "surface"), ("fg", "surface_2"), ("fg_2", "bg"), ("fg_2", "surface"), ("fg_2", "surface_2"),
              ("on_primary", "primary"), ("accent_text", "bg"), ("accent_text", "surface"), ("accent_text", "primary_soft"),
              ("fg", "primary_soft"), ("ok", "ok_bg"), ("warn", "warn_bg"), ("bad", "bad_bg"), ("ok", "surface"), ("warn", "surface"),
              ("bad", "surface"), ("progress", "surface"), ("progress", "progress_bg")]
NONTEXT_PAIRS = [("focus", "bg"), ("focus", "surface")]
results = {}
for name, theme in (("light", light), ("dark", dark)):
    worst = (99.0, "")
    for fg, bg in TEXT_PAIRS:
        r = ratio(theme[fg], theme[bg])
        results[(name, fg, bg)] = r
        worst = min(worst, (r, f"{fg}/{bg}"))
        assert r >= 4.5, f"{name}: text pair {fg}/{bg} = {r:.2f} < 4.5"
    for fg, bg in NONTEXT_PAIRS:
        r = ratio(theme[fg], theme[bg])
        results[(name, fg, bg)] = r
        assert r >= 3.0, f"{name}: non-text pair {fg}/{bg} = {r:.2f} < 3.0"
    results[(name, "worst")] = worst
for step, hexv in scale["chart-dark"].items():
    for surf in (dark["bg"], dark["surface"]):
        assert ratio(hexv, surf) >= 3.0, f"chart-dark-{step} {hexv} on {surf} < 3:1"
# Known, documented non-compliances (kept visible in the docs, never hidden):
KNOWN = {
    "orange_on_white_text": ratio("#FF6B00", "#FFFFFF"),   # orange as text on light fails: only allowed as a fill with carbon text
    "orange_fill_on_light_bg": ratio("#FF6B00", "#F4F4F4"),  # button boundary on light needs a border or the label
    "symbol_orange_on_white": ratio("#FF6B00", "#FFFFFF"),
}

type_ = {
    "font-display": "'Space Grotesk', 'Outfit', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
    "font-body": "'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif",
    "font-mono": "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace",
}
sizes = {"display": ("clamp(2.5rem, 5vw + 1rem, 4rem)", "1.05", "700"), "h1": ("clamp(2rem, 3vw + 1rem, 2.75rem)", "1.1", "700"),
         "h2": ("1.75rem", "1.15", "700"), "h3": ("1.25rem", "1.3", "600"), "body-lg": ("1.125rem", "1.6", "400"),
         "body": ("1rem", "1.6", "400"), "small": ("0.875rem", "1.5", "400"), "caption": ("0.75rem", "1.4", "500"),
         "overline": ("0.75rem", "1.3", "500"), "data": ("1rem", "1.3", "500")}
space = {"0": "0", "1": "4px", "2": "8px", "3": "12px", "4": "16px", "5": "20px", "6": "24px", "8": "32px", "10": "40px", "12": "48px", "16": "64px", "20": "80px"}
radius = {"sm": "10px", "md": "14px", "lg": "16px", "xl": "24px", "full": "999px"}
shadow = {"sm": "0 1px 2px rgb(0 0 0 / 0.40)", "md": "0 6px 24px rgb(0 0 0 / 0.55)", "lg": "0 12px 40px rgb(0 0 0 / 0.65)"}
motion = {"duration-fast": "120ms", "duration-base": "200ms", "duration-slow": "320ms", "ease-rise": "cubic-bezier(0.2, 0.8, 0.2, 1)"}


def block(d, indent="  "):
    return "\n".join(f"{indent}--apx-{kebab(k)}: {v};" for k, v in d.items())


# Dark is the brand default, so it lives on :root; light is opt-in and follows the OS only when asked.
css = ["/* ApeX (platform de cursos livres) - design tokens (generated by scripts/gen_tokens.py; do not edit by hand).",
       "   Same brand as the existing ApeX (docs/brand). Dark is the default; the light theme keeps orange as the action colour.",
       "   Every text pair is verified >= 4.5:1 and every non-text pair >= 3:1 by the generator.",
       "   TENANT THEMING (white-label): a tenant overrides only --apx-primary, --apx-on-primary, --apx-primary-soft,",
       "   --apx-accent-text, --apx-logo and --apx-focus inside its own scope; the platform must re-run the contrast",
       "   check (RF-PLT-009) before accepting the tenant colours. */",
       ":root {"]
for fam, steps in scale.items():
    for step, hexv in steps.items():
        css.append(f"  --apx-{fam}-{step}: {hexv};")
css.append(block(dark))
for k, v in type_.items():
    css.append(f"  --apx-{k}: {v};")
for k, (size, lh, w) in sizes.items():
    css += [f"  --apx-text-{k}-size: {size};", f"  --apx-text-{k}-line: {lh};", f"  --apx-text-{k}-weight: {w};"]
for k, v in space.items():
    css.append(f"  --apx-space-{k}: {v};")
for k, v in radius.items():
    css.append(f"  --apx-radius-{k}: {v};")
for k, v in shadow.items():
    css.append(f"  --apx-shadow-{k}: {v};")
for k, v in motion.items():
    css.append(f"  --apx-{k}: {v};")
css.append("  --apx-focus-ring: 0 0 0 2px var(--apx-bg), 0 0 0 4px var(--apx-focus);")
css.append("  --apx-focus-halo: 0 0 0 4px rgb(255 107 0 / 0.15);")
css.append("  color-scheme: dark;")
css.append("}")
css += ["", ":root[data-theme=\"light\"] {", block(light), "  color-scheme: light;", "}", "",
        "@media (prefers-reduced-motion: reduce) {", "  :root { --apx-duration-fast: 0ms; --apx-duration-base: 0ms; --apx-duration-slow: 0ms; }", "}", ""]
open(OUT + "tokens.css", "w", encoding="utf-8").write("\n".join(css))


def tok(v, t="color"):
    return {"$value": v, "$type": t}


j = {"$description": "ApeX design tokens (W3C DTCG style). Generated by scripts/gen_tokens.py; do not edit by hand.",
     "color": {fam: {s: tok(h) for s, h in steps.items()} for fam, steps in scale.items()},
     "theme": {"dark": {k: tok(v) for k, v in dark.items()}, "light": {k: tok(v) for k, v in light.items()}},
     "font": {"display": tok(type_["font-display"], "fontFamily"), "body": tok(type_["font-body"], "fontFamily"), "mono": tok(type_["font-mono"], "fontFamily")},
     "text": {k: {"size": tok(s, "dimension"), "lineHeight": tok(lh, "number"), "weight": tok(w, "fontWeight")} for k, (s, lh, w) in sizes.items()},
     "space": {k: tok(v, "dimension") for k, v in space.items()},
     "radius": {k: tok(v, "dimension") for k, v in radius.items()},
     "shadow": {k: tok(v, "shadow") for k, v in shadow.items()},
     "motion": {k: tok(v, "duration" if k.startswith("duration") else "cubicBezier") for k, v in motion.items()}}
open(OUT + "tokens.json", "w", encoding="utf-8").write(json.dumps(j, indent=2, ensure_ascii=False) + "\n")

# Consistency checks: every JSON colour appears in the CSS.
css_text = "\n".join(css).lower()
for theme in ("light", "dark"):
    for k, v in j["theme"][theme].items():
        assert v["$value"].lower() in css_text, (theme, k)

print("tokens.css lines:", len(css), "| tokens.json keys:", list(j.keys()))
for name in ("dark", "light"):
    print(f"{name}: pares de texto = {len(TEXT_PAIRS)}; pior = {results[(name, 'worst')][0]:.2f}:1 ({results[(name, 'worst')][1]})")
for k, v in KNOWN.items():
    print(f"known: {k} = {v:.2f}:1")
for key in (("dark", "fg", "bg"), ("dark", "fg_2", "bg"), ("dark", "on_primary", "primary"), ("dark", "progress", "surface"), ("light", "fg", "bg"),
            ("light", "fg_2", "bg"), ("light", "on_primary", "primary"), ("light", "accent_text", "surface"), ("dark", "focus", "bg"), ("light", "focus", "bg")):
    print("  ", key, f"{results[key]:.2f}:1")

# `python3 scripts/gen_tokens.py --table` prints every verified pair as markdown (used to keep Doc 15 section 4.3 honest).
import sys
if "--table" in sys.argv:
    print("\n| Tema | Texto | Fundo | Razão |\n|---|---|---|---|")
    for name, theme in (("dark", dark), ("light", light)):
        for fg, bg in TEXT_PAIRS + NONTEXT_PAIRS:
            print(f"| {name} | {fg} `{theme[fg]}` | {bg} `{theme[bg]}` | {ratio(theme[fg], theme[bg]):.2f}:1 |")

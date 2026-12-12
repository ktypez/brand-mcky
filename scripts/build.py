import os, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

SRC = os.path.expanduser("~/projects/collage/web/static/fonts/sora-latin-800-normal.woff2")
SRC_REG = os.path.expanduser("~/projects/collage/web/static/fonts/sora-latin-400-normal.woff2")
OUT = "/home/admin/projects/brand-mcky"
os.makedirs(OUT + "/svg", exist_ok=True)
os.makedirs(OUT + "/png", exist_ok=True)
os.makedirs(OUT + "/scripts", exist_ok=True)

INK = "#0B0A09"
CREAM = "#FAF7EC"
MUTED = "#8C8578"

font = TTFont(SRC)
upem = font["head"].unitsPerEm
gs = font.getGlyphSet()
cmap = font.getBestCmap()
xh = font["OS/2"].sxHeight / upem

def word_path(text, size, tracking=-0.02):
    x = 0.0; parts = []
    for ch in text:
        glyph = gs[cmap[ord(ch)]]
        pen = SVGPathPen(gs); glyph.draw(pen); d = pen.getCommands()
        if d: parts.append('<path transform="translate(%.3f 0)" d="%s"/>' % (x, d))
        x += glyph.width + tracking * upem
    return "".join(parts), x * size / upem, size / upem

projects = [
  dict(slug="mcky.space", paths="M -13 12 V -12 L 0 -2 L 13 -12 V 12", dots=[(0,-8.0,2.3)], sw=4.2, word="mcky.space", color="#C6E32B", name="mcky.space",
       kicker="THE HUB", role="Portfolio + home for the tools",
       idea="An M that holds the dot of the domain in its valley."),
  dict(slug="truck", paths="M -12 -11 H 5.5 M 5.5 -16.5 L 12.5 -11 L 5.5 -5.5 M 0 -11 V 12", sw=4.2, word="truck", color="#F42C2F", name="TRUCK",
       kicker="SHIFTS + INCOME", role="Shift logging PWA for drivers",
       idea="A T whose crossbar runs out into an arrow: the shift, heading somewhere."),
  dict(slug="data", paths="M -10 12 V -12 H 0 A 12 12 0 0 1 0 12 H -10 M -5.2 -4.4 H 5.0 M -5.2 4.4 H 5.0", sw=4.2, word="data", color="#D8468F", name="DATA Ledger",
       kicker="CUSTOMER LEDGER", role="Private Thai customer card index",
       idea="A D drawn as a card-index drawer with two ruled rows."),
  dict(slug="portal", paths="M -10 12 V -12 M -10 -12 H 0 A 11 6 0 0 1 0 0 H -4.5", sw=4.2, word="portal", color="#4FA894", name="portal",
       kicker="MEMBERS", role="Accounts and identity for mcky",
       idea="A P whose counter opens like a doorway."),
  dict(slug="mem", paths="M -12 12 V -6 A 6 6 0 0 1 0 -6 V 12 M 0 -6 A 6 6 0 0 1 12 -6 V 12", sw=3.6, word="mem", color="#FAF8D0", name="mem",
       kicker="AGENT MEMORY", role="Self-hosted wiki memory service",
       idea="A lowercase m built like three pages standing; the paper seal."),
  dict(slug="vaultctl", paths="M -13 -12 L 0 13 L 13 -12", key=True, sw=4.2, word="vaultctl", color="#C0A062", name="vaultctl",
       kicker="CREDENTIALS VAULT", role="Zero-knowledge secrets on your LAN",
       idea="A V holding a keyhole dial at its centre."),
]

def seal_path(s=21, r=5, ch=9):
    return (f"M {-s+r} {-s} H {s-ch} L {s} {-s+ch} V {s-r} "
            f"A {r} {r} 0 0 1 {s-r} {s} H {-s+r} A {r} {r} 0 0 1 {-s} {s-r} "
            f"V {-s+r} A {r} {r} 0 0 1 {-s+r} {-s} Z")

def letter(p, color=INK):
    out = [f'<g fill="none" stroke="{color}" stroke-width="{p.get("sw",4.2)}" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="10">',
           f'<path d="{p["paths"]}"/>']
    if p.get("slot"): out.append(f'<path d="{p["slot"]}" stroke-width="3.0"/>')
    out.append("</g>")
    for cx, cy, r in p.get("dots", []):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{color}"/>')
    if p.get("key"):
        out.append(f'<circle cx="0" cy="-5.2" r="4.0" fill="none" stroke="{color}" stroke-width="2.6"/>')
        out.append(f'<path d="M -2.1 -2.2 H 2.1 L 1.3 3.6 H -1.3 Z" fill="{color}"/>')
    return "\n    ".join(out)

def seal(p, extra="", scale=1.0):
    inner = f'<g transform="scale({scale})">' if scale != 1.0 else ""
    tail = "</g>" if scale != 1.0 else ""
    return (f'<g transform="translate(32 32) rotate(-6)">\n'
            f'    <path d="{seal_path()}" fill="{p["color"]}"/>{extra}\n'
            f'    {inner}{letter(p)}{tail}\n  </g>')

def icon_svg(p):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
            f'aria-label="{p["name"]}">\n  <rect width="64" height="64" rx="14" fill="{INK}"/>\n  '
            + seal(p) + "\n</svg>\n")

# Maskable: full-bleed ground, mark inside the 80% safe circle.
def maskable_svg(p):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
            f'aria-label="{p["name"]}">\n  <rect width="64" height="64" fill="{INK}"/>\n  '
            + seal(p, scale=0.78) + "\n</svg>\n")

def mark_svg(p):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
            f'aria-label="{p["name"]}">\n  '
            + seal(p, f'\n    <path d="{seal_path()}" fill="none" stroke="{INK}" stroke-width="1.1" opacity=".18"/>')
            + "\n</svg>\n")

def mono_svg(p):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" '
            f'aria-label="{p["name"]}">\n  <g transform="translate(32 32) rotate(-6)">\n'
            f'    <path d="{seal_path()}" fill="none" stroke="{INK}" stroke-width="2.4"/>\n'
            f'    {letter(p)}\n  </g>\n</svg>\n')

def stamp_svg(p):
    knock = letter(p).replace(INK, "black")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="{p["name"]} stamp">\n'
            f'  <defs><mask id="k"><rect width="64" height="64" fill="black"/>\n'
            f'    <g transform="translate(32 32) rotate(-6)"><path d="{seal_path()}" fill="white"/>{knock}</g>\n'
            f'  </mask></defs>\n  <rect width="64" height="64" rx="14" fill="{INK}" mask="url(#k)"/>\n</svg>\n')

lockup_width = {}
def lockup_svg(p, mode):
    size = 58.0
    text, w, sc = word_path(p["word"], size)
    x0 = 64 + 22
    base = 32 + xh * size / 2
    col = CREAM if mode == "dark" else "#14110E"
    W = x0 + w + 2
    lockup_width[p["slug"]] = round(W, 1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.1f} 64" role="img" aria-label="{p["name"]}">\n'
            f'  <rect width="64" height="64" rx="14" fill="{INK}"/>\n  ' + seal(p) + "\n"
            f'  <g transform="translate({x0} {base:.2f}) scale({sc:.6f} {-sc:.6f})" fill="{col}">{text}</g>\n</svg>\n')

for p in projects:
    open(f'{OUT}/svg/{p["slug"]}-icon.svg', "w").write(icon_svg(p))
    open(f'{OUT}/svg/{p["slug"]}-maskable.svg', "w").write(maskable_svg(p))
    open(f'{OUT}/svg/{p["slug"]}-mark.svg', "w").write(mark_svg(p))
    open(f'{OUT}/svg/{p["slug"]}-mono.svg', "w").write(mono_svg(p))
    open(f'{OUT}/svg/{p["slug"]}-stamp.svg', "w").write(stamp_svg(p))
    open(f'{OUT}/svg/{p["slug"]}-lockup-dark.svg', "w").write(lockup_svg(p, "dark"))
    open(f'{OUT}/svg/{p["slug"]}-lockup-light.svg', "w").write(lockup_svg(p, "light"))

# ---- family poster: 1080x720, text outlined so no font install is needed ----
W, H = 1080, 720
cells = []
for i, p in enumerate(projects):
    col, row = i % 3, i // 3
    cx = 200 + col * 340
    cy = 232 + row * 280
    inner = seal(p)
    cells.append(f'<g transform="translate({cx-96} {cy-96}) scale(3)">{inner}</g>')
    text, w, sc = word_path(p["word"], 34, -0.02)
    cells.append(f'<g transform="translate({cx - w/2:.2f} {cy+150}) scale({sc:.6f} {-sc:.6f})" fill="{CREAM}">{text}</g>')
    ktext, kw, ksc = word_path(p["kicker"], 11, 0.16)
    cells.append(f'<g transform="translate({cx - kw/2:.2f} {cy+176}) scale({ksc:.6f} {-ksc:.6f})" fill="{MUTED}">{ktext}</g>')

def head(text, size, x, y, fill, tracking, anchor="start"):
    t, w, sc = word_path(text, size, tracking)
    if anchor == "end": x -= w
    return f'<g transform="translate({x:.2f} {y}) scale({sc:.6f} {-sc:.6f})" fill="{fill}">{t}</g>'

fam = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="mcky.space logo family">
<rect width="{W}" height="{H}" fill="{INK}"/>
{head("MCKY.SPACE - SIX MARKS", 15, 60, 78, CREAM, 0.20)}
{head("ONE SEAL / ROTATED -6 / ONE FLAT COLOUR / INK LETTERFORM", 11.5, 60, 104, MUTED, 0.10)}
{head("2026", 15, W-60, 78, CREAM, 0.20, "end")}
{chr(10).join(cells)}
</svg>'''
open(OUT + "/svg/family.svg", "w").write(fam)

json.dump({"projects":[{k:p[k] for k in ("slug","word","color","name","kicker","role","idea")} for p in projects],
           "lockup_width": lockup_width}, open("/tmp/opencode/brand-meta.json","w"), ensure_ascii=False, indent=1)
print("built", len(projects), "marks", lockup_width)
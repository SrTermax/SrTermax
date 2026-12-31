# Gera os SVGs fixos do perfil em assets/: python tools/assets.py
import os, random
from common import *

# ======================= HERO =======================
def hero():
    W, H = 1200, 440
    parts = []
    # nome
    d_name, w_name = text("SrTermax", 64, 168, 104, wght=800, wdth=112.5, track=-3)
    d_sub, _ = text("Native Windows tools in Rust. APIs in Go.", 68, 218, 25, wght=400, wdth=75)
    # terminal: "ls ~/projects" digitado, depois a lista de projetos e um prompt novo
    size = 21
    adv = advance(size, 400, 75)
    X0 = 68
    rate = 0.06
    lines = [(X0 + adv*2, 286, "ls ~/projects")]
    d_prompt, _ = text("$", X0, 286, size, wght=700, wdth=75)
    typed = []
    t = 0.6
    for (lx, ly, s) in lines:
        d, w = text(s, lx, ly, size, wght=400, wdth=75)
        dur = len(s) * rate
        typed.append(dict(x=lx, y=ly, d=d, w=w, n=len(s), t0=t, t1=t + dur))
        t += dur + 0.18
    t_resp = typed[-1]["t1"] + 0.45
    d_st, w_st = text("intacto/", X0, 322, size, wght=700, wdth=75)
    d_resp, _ = text("  oxibar/  flye.win/  srfibergo/", X0 + w_st, 322, size, wght=400, wdth=75)
    # prompt novo, com o cursor piscando depois dele
    RY = 358
    d_p2, w_p2 = text("$", X0, RY, size, wght=700, wdth=75)
    w_st, w_resp = 0, w_p2 + adv

    # lago de caracteres
    pond_rows = []
    import random
    random.seed(7)
    for r, (yy, op) in enumerate([(392, .5), (418, .28)]):
        s = "".join(random.choice("~      ~~     ") for _ in range(120))
        d, w = text(s, 0, yy, 16, wght=300, wdth=75)
        pond_rows.append((d, op, r))

    duck_size = 300
    vb = list(map(float, DUCK_VB))
    sc = duck_size / vb[2]
    duck_x, duck_y = 810, 62

    tcss = []
    for i, ln in enumerate(typed):
        dur = ln["t1"] - ln["t0"]
        tcss.append(f"#tc{i} rect{{transform:scaleX(0);animation:type {dur:.2f}s steps({ln['n']},end) {ln['t0']:.2f}s forwards}}")
        tcss.append(f".cw{i}{{opacity:0;animation:show .01s linear {ln['t0']:.2f}s forwards}}")
        end = t_resp if i == len(typed) - 1 else ln["t1"] + 0.18
        tcss.append(f".cg{i}{{animation:gone .01s linear {end:.2f}s forwards}}")
        tcss.append(f".ch{i}{{animation:hop{i} {dur:.2f}s steps({ln['n']},end) {ln['t0']:.2f}s forwards}}")
        tcss.append(f"@keyframes hop{i}{{to{{transform:translateX({ln['w']:.1f}px)}}}}")
    tcss.append("@keyframes type{to{transform:scaleX(1)}}")
    TYPE_CSS = "\n    ".join(tcss)
    css = f"""
    .name{{fill:{PAPER}}} .sub{{fill:{MUTED}}} .prompt{{fill:{LIME}}} .cmd{{fill:#d9ddd2}}
    .ok{{fill:{LIME}}} .resp{{fill:#9fe08a}}
    {TYPE_CSS}
    @keyframes show{{to{{opacity:1}}}}
    @keyframes gone{{to{{opacity:0}}}}
    .cursor{{fill:{LIME}}}
    .later{{opacity:0;animation:show .01s linear {t_resp:.2f}s forwards}}
    .blink{{animation:blink 1.05s steps(1) {t_resp:.2f}s infinite}}
    @keyframes blink{{50%{{opacity:0}}}}
    .duck{{transform-box:fill-box;transform-origin:50% 90%;animation:bob 3.2s ease-in-out infinite}}
    @keyframes bob{{0%,100%{{transform:translateY(0) rotate(-1.2deg)}}50%{{transform:translateY(-7px) rotate(1.2deg)}}}}
    .ring{{transform-box:fill-box;transform-origin:center;fill:none;stroke:{LIME};animation:ring 3.2s ease-out infinite}}
    .ring.b{{animation-delay:1.6s}}
    @keyframes ring{{from{{transform:scale(.6);opacity:.4}}to{{transform:scale(1.15);opacity:0}}}}
    .pond{{fill:{LIME}}}
    .drift0{{animation:drift 26s linear infinite}} .drift1{{animation:drift 38s linear infinite reverse}} .drift2{{animation:drift 54s linear infinite}}
    @keyframes drift{{from{{transform:translateX(0)}}to{{transform:translateX(-300px)}}}}
    @media (prefers-reduced-motion:reduce){{*{{animation:none!important}} .later{{opacity:1}} .tc rect{{transform:none}} .cw{{opacity:0}}}}
    """
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
           '<title id="t">SrTermax</title>',
           '<desc id="d">SrTermax, software engineer. A terminal lists the projects intacto, oxibar, flye.win and srfibergo, while a neon rubber duck floats on a pond of tildes.</desc>',
           f"<style>{css}</style>",
           f'<defs><clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
           + "".join(f'<clipPath id="tc{i}" class="tc"><rect x="{ln["x"]-1:.1f}" y="{ln["y"]-24}" width="{ln["w"]+4:.1f}" height="32" style="transform-origin:{ln["x"]-1:.1f}px 0"/></clipPath>' for i, ln in enumerate(typed)) +
           f'<linearGradient id="pf" x1="0" x2="1"><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#fff"/></linearGradient><mask id="pondmask"><rect width="{W}" height="{H}" fill="url(#pf)"/></mask>'
           f'<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{LIME}" stop-opacity=".16"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>'
           '</defs>',
           f'<g clip-path="url(#frame)">',
           f'<rect width="{W}" height="{H}" fill="{INK}"/>',
           f'<ellipse cx="{duck_x + duck_size/2}" cy="{duck_y + duck_size*0.55}" rx="300" ry="230" fill="url(#halo)"/>',
           ]
    for d, op, r in pond_rows:
        out.append(f'<g mask="url(#pondmask)"><g class="drift{r}" opacity="{op}"><path class="pond" d="{d}"/><path class="pond" transform="translate(300 0)" d="{d}"/></g></g>')
    # aneis na agua
    wy = duck_y + duck_size * 0.94
    cx = duck_x + duck_size * 0.53
    out.append(f'<ellipse class="ring" cx="{cx}" cy="{wy}" rx="150" ry="16" stroke-width="1.5"/>')
    out.append(f'<ellipse class="ring b" cx="{cx}" cy="{wy}" rx="150" ry="16" stroke-width="1.5"/>')
    out.append(f'<g transform="translate({duck_x} {duck_y}) scale({sc:.4f}) translate({-vb[0]} {-vb[1]})"><g class="duck">{duck_inner("h")}</g></g>')
    out += [
        f'<path class="name" d="{d_name}"/>',
        f'<path class="sub" d="{d_sub}"/>',
        f'<path class="prompt" d="{d_prompt}"/>',
    ]
    for i, ln in enumerate(typed):
        out.append(f'<g clip-path="url(#tc{i})"><path class="cmd" d="{ln["d"]}"/></g>')
        out.append(f'<g class="cw cw{i}"><g class="cg{i}"><rect class="cursor ch{i}" x="{ln["x"]:.1f}" y="{ln["y"]-17}" width="{adv*0.9:.1f}" height="22"/></g></g>')
    out += [
        f'<g class="later"><path class="ok" d="{d_st}"/><path class="resp" d="{d_resp}"/><path class="prompt" d="{d_p2}"/></g>',
        f'<g class="later"><rect class="cursor blink" x="{X0 + w_st + w_resp + 6:.1f}" y="{RY - 17}" width="{adv*0.9:.1f}" height="22"/></g>',
        '</g>',
        f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="17.5" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.5"/>',
        "</svg>"]
    return "\n".join(out)

# ======================= OXIBAR (barra do Windows centralizando) =======================
def oxibar():
    W, H = 1200, 214
    tb_y, tb_h = 150, 64
    slot = 66
    left0 = 40 + 74            # depois do botao iniciar
    n = 6
    center6 = W/2 - n*slot/2
    center7 = W/2 - (n+1)*slot/2
    dx6 = center6 - left0
    dx7 = center7 - left0
    T = 9.0
    def pct(t): return f"{t/T*100:.2f}%"
    # linha do tempo (s): 0-1.4 esquerda | 1.4-2.3 centraliza | 4.2 abre app novo (recentraliza) | 6.6 fecha | 8.4 some e volta
    ease = "cubic-bezier(.33,1,.68,1)"
    css = f"""
    .grp{{animation:slide {T}s infinite}}
    @keyframes slide{{
      0%,{pct(1.4)}{{transform:translateX(0);animation-timing-function:{ease}}}
      {pct(2.3)},{pct(4.2)}{{transform:translateX({dx6:.1f}px);animation-timing-function:{ease}}}
      {pct(4.7)},{pct(6.6)}{{transform:translateX({dx7:.1f}px);animation-timing-function:{ease}}}
      {pct(7.1)},{pct(8.4)}{{transform:translateX({dx6:.1f}px)}}
      {pct(8.45)},100%{{transform:translateX(0)}}
    }}
    .fade{{animation:fade {T}s infinite}}
    @keyframes fade{{0%,{pct(8.0)}{{opacity:1}}{pct(8.4)},{pct(8.45)}{{opacity:0}}{pct(8.9)},100%{{opacity:1}}}}
    .new{{transform-box:fill-box;transform-origin:50% 50%;animation:pop {T}s infinite}}
    @keyframes pop{{0%,{pct(4.2)}{{transform:scale(0);opacity:0}}{pct(4.6)}{{transform:scale(1);opacity:1}}{pct(6.6)}{{transform:scale(1);opacity:1}}{pct(6.9)},100%{{transform:scale(0);opacity:0}}}}
    .lblA{{animation:la {T}s infinite}} .lblB{{animation:lb {T}s infinite}}
    @keyframes la{{0%,{pct(1.3)}{{opacity:1}}{pct(1.5)},{pct(8.4)}{{opacity:0}}{pct(8.6)},100%{{opacity:1}}}}
    @keyframes lb{{0%,{pct(1.3)}{{opacity:0}}{pct(1.5)},{pct(8.2)}{{opacity:1}}{pct(8.4)},100%{{opacity:0}}}}
    @media (prefers-reduced-motion:reduce){{.grp{{animation:none;transform:translateX({dx6:.1f}px)}} .new,.fade{{animation:none}} .new{{opacity:0}} .lblA{{animation:none;opacity:0}} .lblB{{animation:none;opacity:1}}}}
    """
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ot od">',
           '<title id="ot">Oxibar</title>',
           '<desc id="od">A Windows 10 taskbar whose app icons slide from the left to the center, and re-center when a new app opens.</desc>',
           f"<style>{css}</style>",
           f'<defs><clipPath id="of"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
           '<linearGradient id="rust" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F4743B"/><stop offset="1" stop-color="#A32E0C"/></linearGradient>'
           '<linearGradient id="wall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#16202a"/><stop offset=".6" stop-color="#0f1419"/><stop offset="1" stop-color="#1a1410"/></linearGradient>'
           '</defs>',
           '<g clip-path="url(#of)">',
           f'<rect width="{W}" height="{H}" fill="url(#wall)"/>']
    # marca + titulo
    mx, my, ms = 40, 34, 64
    out.append(f'<rect x="{mx}" y="{my}" width="{ms}" height="{ms}" rx="16" fill="url(#rust)"/>')
    tw, gap = 12, 4
    for i in range(3):
        out.append(f'<rect x="{mx + 32 - (3*tw+2*gap)/2 + i*(tw+gap):.1f}" y="{my+24}" width="{tw}" height="{tw}" rx="3" fill="#fff"/>')
    out.append(f'<rect x="{mx+14}" y="{my+42}" width="{ms-28}" height="3" rx="1.5" fill="#fff" opacity=".85"/>')
    d, _ = text("Oxibar", 124, 70, 34, wght=800, wdth=112.5, track=-1)
    out.append(f'<path fill="{PAPER}" d="{d}"/>')
    d, _ = text("Windows 10 taskbar, centered like Windows 11. Native Rust, ~3 MB of RAM.", 126, 98, 17, wght=400, wdth=75)
    out.append(f'<path fill="{MUTED}" d="{d}"/>')
    dA, wA = text("without Oxibar", 0, 0, 15, wght=500, wdth=75)
    dB, wB = text("with Oxibar", 0, 0, 15, wght=500, wdth=75)
    out.append(f'<g class="lblA" transform="translate({W-40-wA:.1f} 70)"><path fill="{MUTED}" d="{dA}"/></g>')
    out.append(f'<g class="lblB" transform="translate({W-40-wB:.1f} 70)"><path fill="#F4743B" d="{dB}"/></g>')
    # barra
    out.append(f'<rect x="0" y="{tb_y}" width="{W}" height="{tb_h}" fill="#101215" fill-opacity=".92"/>')
    out.append(f'<rect x="0" y="{tb_y}" width="{W}" height="1" fill="#fff" fill-opacity=".06"/>')
    # botao iniciar generico (4 quadrados)
    sx, sy = 52, tb_y + tb_h/2 - 11
    for i in range(2):
        for j in range(2):
            out.append(f'<rect x="{sx + i*12}" y="{sy + j*12}" width="10" height="10" rx="1.5" fill="#cfd3d8"/>')
    # bandeja + relogio
    d, w = text("21:47", 0, 0, 16, wght=400, wdth=75)
    out.append(f'<path fill="#cfd3d8" transform="translate({W-30-w:.1f} {tb_y+tb_h/2+6})" d="{d}"/>')
    for k in range(3):
        out.append(f'<circle cx="{W-110-k*30}" cy="{tb_y+tb_h/2}" r="5" fill="#8b9096"/>')
    # icones genericos
    icons = [
        ("#e8b23a", "folder"), ("#3d8bfd", "globe"), ("#2b2f36", "term"),
        ("#1db954", "note"), ("#7c6cf2", "chat"), (LIME, "code"),
    ]
    def icon(kind, col, x, y):
        s = 36
        g = [f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="9" fill="{col}"/>']
        cxx, cyy = x + s/2, y + s/2
        if kind == "folder":
            g.append(f'<path d="M{x+8} {y+12}h8l3 3h9v11h-20z" fill="#5a3d00" opacity=".55"/>')
        elif kind == "globe":
            g.append(f'<circle cx="{cxx}" cy="{cyy}" r="10" fill="none" stroke="#fff" stroke-width="2.2"/><ellipse cx="{cxx}" cy="{cyy}" rx="4.5" ry="10" fill="none" stroke="#fff" stroke-width="2"/><path d="M{cxx-10} {cyy}h20" stroke="#fff" stroke-width="2"/>')
        elif kind == "term":
            g.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" rx="9" fill="none" stroke="#4a515c" stroke-width="1.5"/><path d="M{x+9} {y+12}l6 6-6 6" fill="none" stroke="{LIME}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/><path d="M{x+18} {y+25}h9" stroke="#e6e8eb" stroke-width="2.6" stroke-linecap="round"/>')
        elif kind == "note":
            g.append(f'<path d="M{cxx-2} {y+9}v14a4 4 0 1 1-2.6-3.7V{y+9}l10-2v4z" fill="#08140c"/>')
        elif kind == "chat":
            g.append(f'<path d="M{x+8} {y+10}h20v13h-12l-5 4v-4h-3z" fill="#fff"/>')
        elif kind == "code":
            g.append(f'<path d="M{x+13} {y+12}l-6 6 6 6M{x+23} {y+12}l6 6-6 6" fill="none" stroke="#101215" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>')
        elif kind == "new":
            g.append(f'<path d="M{cxx} {y+9}l9 9-9 9-9-9z" fill="#fff" opacity=".92"/>')
        return "".join(g)
    iy = tb_y + (tb_h - 36)/2
    grp = ['<g class="fade"><g class="grp">']
    for i, (col, kind) in enumerate(icons):
        x = left0 + i*slot + (slot-36)/2
        grp.append(icon(kind, col, x, iy))
        # indicador de app aberto
        if i in (1, 2, 5):
            grp.append(f'<rect x="{x+4}" y="{tb_y+tb_h-3}" width="28" height="3" fill="#7cc1ff"/>')
    xn = left0 + n*slot + (slot-36)/2
    grp.append(f'<g class="new">{icon("new", "#e0457b", xn, iy)}<rect x="{xn+4}" y="{tb_y+tb_h-3}" width="28" height="3" fill="#7cc1ff"/></g>')
    grp.append('</g></g>')
    out += grp
    out.append('</g>')
    out.append(f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="17.5" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.5"/>')
    out.append("</svg>")
    return "\n".join(out)

# ======================= INTACTO (troca o Windows, o resto do disco fica) =======================
def intacto():
    W, H = 1200, 214
    STEEL, RUST, TEAL = "#707c83", "#c2491c", "#3a9c88"
    T = 9.0
    def pct(t): return f"{t/T*100:.2f}%"
    ease = "cubic-bezier(.33,1,.68,1)"
    # linha do tempo (s): 0-1.6 Windows 10 | 1.6-2.4 sai | 2.4-3.3 entra o 11 | 3.3-8.2 fica | 8.2-9 volta
    css = f"""
    .old{{transform-box:fill-box;transform-origin:0 50%;animation:old {T}s infinite}}
    @keyframes old{{0%,{pct(1.6)}{{transform:scaleX(1);opacity:1;animation-timing-function:{ease}}}{pct(2.4)},{pct(8.2)}{{transform:scaleX(0);opacity:0}}{pct(8.8)},100%{{transform:scaleX(1);opacity:1}}}}
    .neu{{transform-box:fill-box;transform-origin:0 50%;animation:neu {T}s infinite}}
    @keyframes neu{{0%,{pct(2.4)}{{transform:scaleX(0);opacity:0;animation-timing-function:{ease}}}{pct(3.3)},{pct(8.2)}{{transform:scaleX(1);opacity:1}}{pct(8.8)},100%{{transform:scaleX(1);opacity:0}}}}
    .lold{{animation:lold {T}s infinite}} .lneu{{animation:lneu {T}s infinite}}
    @keyframes lold{{0%,{pct(1.4)}{{opacity:1}}{pct(1.7)},{pct(8.6)}{{opacity:0}}{pct(8.9)},100%{{opacity:1}}}}
    @keyframes lneu{{0%,{pct(3.1)}{{opacity:0}}{pct(3.5)},{pct(8.2)}{{opacity:1}}{pct(8.6)},100%{{opacity:0}}}}
    .keep{{animation:keep {T}s infinite}}
    @keyframes keep{{0%,{pct(1.6)}{{opacity:0}}{pct(2.0)},{pct(8.2)}{{opacity:1}}{pct(8.6)},100%{{opacity:0}}}}
    .glow{{animation:glow {T}s infinite}}
    @keyframes glow{{0%,{pct(1.6)}{{stroke-opacity:0}}{pct(2.0)}{{stroke-opacity:.9}}{pct(3.6)},100%{{stroke-opacity:0}}}}
    @media (prefers-reduced-motion:reduce){{.old,.lold{{animation:none;opacity:0}} .neu,.lneu,.keep{{animation:none;opacity:1;transform:none}} .glow{{animation:none;stroke-opacity:0}}}}
    """
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="it id">',
           '<title id="it">Intacto</title>',
           '<desc id="id">A disk bar: the Windows 10 segment is swapped for Windows 11 while games, files, browsers and logins stay in place.</desc>',
           f"<style>{css}</style>",
           f'<defs><clipPath id="if"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
           '<linearGradient id="iwall" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d2226"/><stop offset=".6" stop-color="#15191c"/><stop offset="1" stop-color="#111416"/></linearGradient>'
           '</defs>',
           '<g clip-path="url(#if)">',
           f'<rect width="{W}" height="{H}" fill="url(#iwall)"/>']
    # marca: tres barras numa caixa, como o icone do app
    mx, my, ms = 40, 34, 64
    out.append(f'<rect x="{mx}" y="{my}" width="{ms}" height="{ms}" rx="14" fill="#2b3236" stroke="#3a4247" stroke-width="1.5"/>')
    for i, c in enumerate([STEEL, RUST, TEAL]):
        out.append(f'<rect x="{mx + 15 + i*13}" y="{my+15}" width="9" height="34" rx="2.5" fill="{c}"/>')
    d, _ = text("Intacto", 124, 70, 34, wght=800, wdth=112.5, track=-1)
    out.append(f'<path fill="{PAPER}" d="{d}"/>')
    d, _ = text("Swap Windows without formatting. Encrypted backup, games stay installed.", 126, 98, 17, wght=400, wdth=75)
    out.append(f'<path fill="{MUTED}" d="{d}"/>')
    dA, wA = text("Windows 10", 0, 0, 15, wght=500, wdth=75)
    dB, wB = text("nothing left behind", 0, 0, 15, wght=500, wdth=75)
    out.append(f'<g class="lold" transform="translate({W-40-wA:.1f} 70)"><path fill="{MUTED}" d="{dA}"/></g>')
    out.append(f'<g class="lneu" transform="translate({W-40-wB:.1f} 70)"><path fill="{TEAL}" d="{dB}"/></g>')
    # barra do disco
    bx, by, bh, bw = 40, 140, 46, W - 80
    out.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="6" fill="#0e1113" stroke="#2b3236" stroke-width="1.5"/>')
    segs = [("Games", 280, "#59646a"), ("Pictures", 140, TEAL), ("Documents", 140, "#33897a"),
            ("Browsers", 120, "#2f7d6f"), ("Logins", 100, "#2b7266"), ("Saves", 90, "#27675c")]
    win_w = 250
    x = bx + 3
    def seg(cls, x, w, col, label, lcls=""):
        dl, _ = text(label, 0, 0, 15, wght=600, wdth=75)
        return (f'<g class="{cls}"><rect x="{x:.1f}" y="{by+3}" width="{w-3:.1f}" height="{bh-6}" rx="3.5" fill="{col}"/>'
                f'<path class="{lcls}" fill="{PAPER}" transform="translate({x+12:.1f} {by+bh/2+5.5})" d="{dl}"/></g>')
    out.append(seg("old", x, win_w, STEEL, "Windows 10"))
    out.append(seg("neu", x, win_w, RUST, "Windows 11"))
    x += win_w
    for label, w, col in segs:
        out.append(seg("", x, w, col, label))
        out.append(f'<rect class="glow" x="{x:.1f}" y="{by+3}" width="{w-3:.1f}" height="{bh-6}" rx="3.5" fill="none" stroke="{LIME}" stroke-width="1.5" stroke-opacity="0"/>')
        # visto de "ficou no lugar"
        cx, cy = x + w - 16, by + bh/2
        out.append(f'<path class="keep" d="M{cx-5} {cy}l3.5 3.5 6.5-7" fill="none" stroke="{PAPER}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        x += w
    out.append('</g>')
    out.append(f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="17.5" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.5"/>')
    out.append("</svg>")
    return "\n".join(out)

# ======================= RODAPE =======================
def footer():
    W, H = 1200, 150
    size = 120
    vb = list(map(float, DUCK_VB))
    sc = size / vb[2]
    d1, w1 = text("Stuck on a bug? Explain it to the duck.", 0, 0, 22, wght=500, wdth=75)
    d2, w2 = text("It works more often than it should.", 0, 0, 18, wght=300, wdth=75)
    tx = W/2 - 10
    css = f""".duck{{transform-box:fill-box;transform-origin:50% 90%;animation:bob 3.2s ease-in-out infinite}}
    @keyframes bob{{0%,100%{{transform:translateY(0) rotate(-1.2deg)}}50%{{transform:translateY(-4px) rotate(1.2deg)}}}}
    @media (prefers-reduced-motion:reduce){{.duck{{animation:none}}}}"""
    total = size + 24 + max(w1, w2)
    x0 = (W - total) / 2
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ft">',
           '<title id="ft">Stuck on a bug? Explain it to the duck.</title>',
           f"<style>{css}</style>",
           f'<g transform="translate({x0:.1f} 14) scale({sc:.4f}) translate({-vb[0]} {-vb[1]})"><g class="duck">{duck_inner("f")}</g></g>',
           f'<path fill="#8d9387" transform="translate({x0+size+24:.1f} 70)" d="{d1}"/>',
           f'<path fill="#8d9387" fill-opacity=".7" transform="translate({x0+size+24:.1f} 100)" d="{d2}"/>',
           "</svg>"]
    return "\n".join(out)

if __name__ == "__main__":
    out = os.path.join(HERE, "..", "assets")
    os.makedirs(out, exist_ok=True)
    for name, fn in [("hero", hero), ("oxibar", oxibar), ("intacto", intacto), ("duck-footer", footer)]:
        s = fn()
        open(os.path.join(out, f"{name}.svg"), "w", encoding="utf-8").write(s)
        print(name, len(s.encode()), "bytes")

# O lago: calendario de contribuicoes do ultimo ano com o pato nadando por cima.
#   GITHUB_TOKEN=... python tools/pond.py <saida.svg> [usuario]
# Roda todo dia pelo .github/workflows/pond.yml e publica no branch "output".
import json, os, sys, urllib.request
from datetime import date
from common import *

USER = sys.argv[2] if len(sys.argv) > 2 else "SrTermax"
OUT = sys.argv[1] if len(sys.argv) > 1 else "pond.svg"

QUERY = """query($login:String!){user(login:$login){
  contributionsCollection{contributionCalendar{totalContributions
    weeks{contributionDays{date contributionCount contributionLevel weekday}}}}}}"""

def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"], "User-Agent": "srtermax-pond"},
    )
    data = json.load(urllib.request.urlopen(req, timeout=30))
    if "errors" in data:
        raise SystemExit(data["errors"])
    return data["data"]["user"]["contributionsCollection"]["contributionCalendar"]

def streaks(days):
    counts = [d["contributionCount"] for d in days]
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    i = len(counts) - 1
    if counts and counts[i] == 0:
        i -= 1  # hoje ainda pode ter commit; conta a partir de ontem
    current = 0
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1
    return current, longest

LEVEL = {"NONE": "#15181b", "FIRST_QUARTILE": "#2b3b12", "SECOND_QUARTILE": "#4d6b17",
         "THIRD_QUARTILE": "#86a72a", "FOURTH_QUARTILE": "#cdf349"}

def plural(n, one, many):
    return f"{n:,} {one if n == 1 else many}"

def render(cal):
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    total = cal["totalContributions"]
    cur, longest = streaks(days)

    W, H = 1200, 336
    cell, step = 17, 21
    gx = (W - len(weeks) * step + (step - cell)) / 2
    gy = 132
    P = 30.0  # segundos pra atravessar

    parts = []
    d, _ = text(f"{plural(total, 'contribution', 'contributions')} in the last year", 0, 0, 26, wght=700, wdth=100)
    parts.append(f'<path fill="{PAPER}" transform="translate({gx:.1f} 66)" d="{d}"/>')
    d, w = text(f"current streak {plural(cur, 'day', 'days')}, longest {plural(longest, 'day', 'days')}", 0, 0, 16, wght=400, wdth=75)
    parts.append(f'<path fill="{MUTED}" transform="translate({W - gx - w + (step - cell):.1f} 66)" d="{d}"/>')

    # meses
    last_m = None
    for c, wk in enumerate(weeks):
        first = wk["contributionDays"][0]["date"]
        m = int(first[5:7])
        if m != last_m and c < len(weeks) - 2:
            if last_m is not None or wk["contributionDays"][0]["weekday"] == 0:
                name = date(2000, m, 1).strftime("%b")
                d, _ = text(name, 0, 0, 13, wght=400, wdth=75)
                parts.append(f'<path fill="{MUTED}" transform="translate({gx + c*step:.1f} {gy - 12})" d="{d}"/>')
            last_m = m

    # celulas
    cells = []
    for c, wk in enumerate(weeks):
        for dd in wk["contributionDays"]:
            r = dd["weekday"]
            cells.append(f'<rect x="{gx + c*step:.1f}" y="{gy + r*step}" width="{cell}" height="{cell}" rx="3.5" fill="{LEVEL[dd["contributionLevel"]]}"/>')
    parts.append("<g>" + "".join(cells) + "</g>")

    # rastro: cada coluna acende quando o pato passa por ela
    xr = gx + len(weeks) * step + 20          # pato comeca a direita (hoje)
    xl = gx - 110                              # e sai pela esquerda (um ano atras)
    duck = 76
    wake = []
    for c in range(len(weeks)):
        cx = gx + c*step + cell/2
        t = (xr + duck*0.35 - cx) / (xr - xl) * P
        wake.append(f'<rect class="wk" style="animation-delay:{t:.2f}s" x="{gx + c*step - 2:.1f}" y="{gy - 2}" width="{cell + 4}" height="{7*step - step + cell + 4}" rx="5"/>')
    parts.append("<g>" + "".join(wake) + "</g>")

    vb = list(map(float, DUCK_VB))
    sc = duck / vb[2]
    lane = gy + 3*step + cell/2 - duck*0.62
    parts.append(f'<g class="swim"><g transform="translate({xr:.1f} {lane:.1f}) scale({sc:.4f}) translate({-vb[0]} {-vb[1]})"><g class="bob">{duck_inner("p")}</g></g></g>')

    # legenda
    ly = gy + 7*step + 22
    d, wl = text("less", 0, 0, 13, wght=400, wdth=75)
    lx = W - gx - (5*15 + 8) - 40
    parts.append(f'<path fill="{MUTED}" transform="translate({lx - wl - 8:.1f} {ly + 11})" d="{d}"/>')
    for i, col in enumerate(LEVEL.values()):
        parts.append(f'<rect x="{lx + i*15:.1f}" y="{ly}" width="12" height="12" rx="3" fill="{col}"/>')
    d, _ = text("more", 0, 0, 13, wght=400, wdth=75)
    parts.append(f'<path fill="{MUTED}" transform="translate({lx + 5*15 + 6:.1f} {ly + 11})" d="{d}"/>')
    d, _ = text(f"updated {date.today().isoformat()}", 0, 0, 13, wght=400, wdth=75)
    parts.append(f'<path fill="{MUTED}" fill-opacity=".6" transform="translate({gx:.1f} {ly + 11})" d="{d}"/>')

    css = f""".wk{{fill:{LIME};opacity:0;animation:wake {P}s linear infinite}}
    @keyframes wake{{0%{{opacity:.28}}9%{{opacity:0}}100%{{opacity:0}}}}
    .swim{{animation:swim {P}s linear infinite}}
    @keyframes swim{{from{{transform:translateX(0)}}to{{transform:translateX({-(xr - xl):.1f}px)}}}}
    .bob{{transform-box:fill-box;transform-origin:50% 90%;animation:bob 2.6s ease-in-out infinite}}
    @keyframes bob{{0%,100%{{transform:translateY(0) rotate(-2deg)}}50%{{transform:translateY(-5px) rotate(2deg)}}}}
    @media (prefers-reduced-motion:reduce){{.wk,.swim,.bob{{animation:none}} .swim{{display:none}}}}"""
    desc = f"{USER}'s GitHub contributions in the last year: {total}. Current streak {cur} days, longest {longest} days. A rubber duck swims across the calendar."
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="pt pd">',
        f'<title id="pt">{USER} contributions</title><desc id="pd">{desc}</desc>',
        f"<style>{css}</style>",
        f'<defs><clipPath id="pf"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>',
        '<g clip-path="url(#pf)">',
        f'<rect width="{W}" height="{H}" fill="{INK}"/>',
        *parts,
        "</g>",
        f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="17.5" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="1.5"/>',
        "</svg>"])

if __name__ == "__main__":
    svg = render(fetch())
    os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(svg)
    print(OUT, len(svg.encode()), "bytes")

"""Draw the animated header and skill icons in light and dark versions.

Icon shapes come from Simple Icons (CC0). Run with: python make_art.py path/to/icons
"""

import re
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).with_name("assets")
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": {"ink": "#1f2328", "muted": "#59636e", "accent": "#0f766e", "dot": "#c2410c"},
    "dark": {"ink": "#f0f6fc", "muted": "#9198a1", "accent": "#2dd4bf", "dot": "#fb923c"},
}
LINES = ["Statistics and causal inference", "RAG and AI agents, properly tested", "Next: AI governance"]
# name on the page, icon file, light colour, dark colour
ICONS = [
    ("Python", "python", "#3776ab", "#6cb2eb"),
    ("NumPy", "numpy", "#013243", "#4dabcf"),
    ("pandas", "pandas", "#150458", "#a78bfa"),
    ("SciPy", "scipy", "#0a6ebd", "#7cb7f0"),
    ("scikit-learn", "scikitlearn", "#c25e00", "#f7931e"),
    ("PyTorch", "pytorch", "#d63a1c", "#ee6a4c"),
    ("Transformers", "huggingface", "#a16207", "#ffd21e"),
    ("PySpark", "apachespark", "#c2410c", "#f08a5d"),
    ("Jupyter", "jupyter", "#c2560c", "#f37726"),
    ("Actions", "githubactions", "#1f6feb", "#58a6ff"),
]
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}"


def header(c):
    """Points are simulated; the line and 95% band are a real least-squares fit to them."""
    rng = np.random.default_rng(4)
    x = np.sort(rng.uniform(0, 1, 26))
    y = 0.15 + 0.62 * x + rng.normal(0, 0.11, len(x))
    slope, intercept = np.polyfit(x, y, 1)
    error = np.sqrt(((y - intercept - slope * x) ** 2).sum() / (len(x) - 2))
    grid = np.linspace(0, 1, 30)
    spread = np.sqrt(1 / len(x) + (grid - x.mean()) ** 2 / ((x - x.mean()) ** 2).sum())
    half = 2.064 * error * spread  # t quantile for 24 degrees of freedom
    fit = intercept + slope * grid

    def px(a, b):
        return f"{545 + 265 * a:.1f},{180 - 150 * b:.1f}"

    band = " ".join(px(a, b) for a, b in zip(grid, fit + half))
    band += " " + " ".join(px(a, b) for a, b in zip(grid[::-1], (fit - half)[::-1]))
    dots = "".join(
        '<circle class="d" cx="{}" cy="{}" r="4" style="animation-delay:{:.2f}s"/>'.format(
            *px(a, b).split(","), 0.2 + 0.05 * i
        )
        for i, (a, b) in enumerate(zip(x, y))
    )
    lines = "".join(
        f'<text class="t" x="24" y="128" style="animation-delay:{3 * i}s">{line}</text>'
        for i, line in enumerate(LINES)
    )
    (x1, y1), (x2, y2) = px(0, fit[0]).split(","), px(1, fit[-1]).split(",")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 210" role="img">
<title>Amrutha Kakumani, data science master's student at UMBC</title>
<style>
text{{font-family:{FONT}}}
.n{{font-size:42px;font-weight:700;fill:{c["ink"]};letter-spacing:-.8px}}
.u{{font-size:16px;fill:{c["muted"]}}}
.t{{font-size:21px;font-weight:600;fill:{c["accent"]};opacity:0;animation:t 9s infinite}}
.a{{stroke:{c["muted"]};stroke-opacity:.45;fill:none}}
.d{{fill:{c["dot"]};opacity:0;animation:d .5s ease-out forwards}}
.b{{fill:{c["accent"]};opacity:0;animation:b 1s 2.7s forwards}}
.l{{stroke:{c["accent"]};stroke-width:3;stroke-linecap:round;stroke-dasharray:330;
stroke-dashoffset:330;animation:l 1.2s 1.7s ease-in-out forwards}}
@keyframes t{{0%{{opacity:0}}4%,29%{{opacity:1}}33%,100%{{opacity:0}}}}
@keyframes d{{from{{opacity:0;transform:translateY(-14px)}}to{{opacity:.85;transform:none}}}}
@keyframes b{{to{{opacity:.18}}}}
@keyframes l{{to{{stroke-dashoffset:0}}}}
{STILL}.d{{opacity:.85}}.b{{opacity:.18}}.l{{stroke-dashoffset:0}}.t:first-of-type{{opacity:1}}}}
</style>
<g>{lines}</g>
<text class="n" x="22" y="84">Amrutha Kakumani</text>
<text class="u" x="24" y="162">Data science master's student · UMBC</text>
<path class="a" d="M536 20V190H820"/>
<polygon class="b" points="{band}"/>
{dots}
<line class="l" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>
</svg>
"""


def skills(c, theme, folder):
    cells = []
    for i, (label, file, light, dark) in enumerate(ICONS):
        path = re.search(r'<path d="([^"]+)"', (folder / f"{file}.svg").read_text()).group(1)
        cells.append(
            f'<g transform="translate({84 * i},0)"><g class="i" style="animation-delay:{0.12 * i:.2f}s">'
            f'<path fill="{dark if theme == "dark" else light}" transform="translate(24,14) scale(1.5)"'
            f' d="{path}"/></g><text x="42" y="76">{label}</text></g>'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 90" role="img">
<title>{", ".join(i[0] for i in ICONS)}</title>
<style>
text{{font:12px {FONT};fill:{c["muted"]};text-anchor:middle}}
.i{{animation:f 3.6s ease-in-out infinite}}
@keyframes f{{0%,40%,100%{{transform:none}}20%{{transform:translateY(-7px)}}}}
{STILL}}}
</style>
{"".join(cells)}
</svg>
"""


if __name__ == "__main__":
    icons = Path(sys.argv[1])
    OUT.mkdir(exist_ok=True)
    for name, colours in THEMES.items():
        (OUT / f"header-{name}.svg").write_text(header(colours), encoding="utf-8")
        (OUT / f"skills-{name}.svg").write_text(skills(colours, name, icons), encoding="utf-8")

"""Build the Stillframe VR wiki into site/dist.

Pages are the Markdown files listed in PAGES; figures come from figures.py;
static files come from assets/. GitHub Actions runs this on every push.
"""
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "site" / "dist"
PANDOC = os.environ.get("PANDOC") or shutil.which("pandoc") or "/gpfs/projects/shlneuroai/weihanx/tools/pandoc/bin/pandoc"

# (file name without .md, page title) in sidebar order
PAGES = [
    ("background", "Project background"),
    ("team", "Team profiles"),
    ("charter", "Team charter"),
    ("plan", "Project plan"),
    ("stakeholders", "Stakeholder analysis"),
    ("req", "Requirements"),
    ("conops", "Concept & CONOPS"),
    ("trade", "Pugh matrix & utility analysis"),
    ("design", "System design"),
    ("test", "Test plan"),
    ("risks", "Failure modes & mitigation"),
    ("constraints", "Real-world constraints"),
    ("standards", "Engineering standards"),
]

COVER = ('<div class="cover"><div><h2>Two measurements, one headset</h2><p>Heart rate and breathing rate '
         'in seated VR, with a clear signal when either is lost.</p></div>'
         '<img src="placement.svg" alt="Two body-worn sensors beneath a VR headset"></div>')

SEARCH = ("Stillframe VR engineering design wiki for an EE 496 system synthesis project: a seated VR headset panel "
          "showing heart rate and breathing rate from two wearable sensors. Pages cover team, plan, requirements, "
          "CONOPS, trade study, design, test plan, risks, constraints and standards, mostly as diagrams and charts.")


def url(key):
    return ("index" if key == "background" else key) + ".html"


def page(i, key, title, nav):
    body = subprocess.check_output([PANDOC, "-f", "gfm", "-t", "html5", "--wrap=none"],
                                   input=(ROOT / f"{key}.md").read_text(), text=True)
    body = re.sub(r"<table.*?</table>", lambda m: f'<div class="tbl">{m[0]}</div>', body, flags=re.S)
    if key == "background":
        body = COVER + body
    links = "".join(f'<a href="{url(PAGES[j][0])}">{p} {escape(PAGES[j][1])}</a>'
                    for j, p in ((i - 1, "‹"), (i + 1, "Next ·")) if 0 <= j < len(PAGES))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)} | Stillframe VR</title><meta name="claude:search" content="{SEARCH}"><link rel="icon" href="logo.svg"><link rel="stylesheet" href="style.css"></head><body><header><a href="index.html"><img src="logo.svg" alt="">Stillframe VR</a><span>EE 496 · System synthesis</span></header><details class="mobile"><summary>Browse wiki</summary>{nav(key)}</details><div class="layout"><aside>{nav(key)}</aside><main><h1>{escape(title)}</h1><article>{body}</article><footer class="next">{links}</footer></main></div></body></html>"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for f in (ROOT / "assets").iterdir():
        shutil.copy(f, OUT / f.name)
    if shutil.which("dot"):
        subprocess.run(["dot", "-Tpng", str(ROOT / "architecture.dot"), "-o", str(OUT / "architecture.png")], check=True)
    else:
        shutil.copy(ROOT / "architecture.png", OUT / "architecture.png")
    subprocess.run([sys.executable, str(ROOT / "figures.py")], check=True)

    def nav(current):
        return ('<nav aria-label="Wiki pages"><p>Project wiki</p>' + "".join(
            f'<a {"aria-current=page " if k == current else ""}href="{url(k)}">{escape(t)}</a>'
            for k, t in PAGES) + "</nav>")

    # Add a content hash to every local file link so browsers never show a cached old figure.
    version = {f.name: hashlib.sha1(f.read_bytes()).hexdigest()[:8] for f in OUT.iterdir() if f.is_file()}

    def bust(html):
        return re.sub(r'(src|href)="([^"?#:]+\.(?:svg|png|css|js))"',
                      lambda m: f'{m[1]}="{m[2]}?v={version[m[2]]}"' if m[2] in version else m[0], html)

    for i, (key, title) in enumerate(PAGES):
        (OUT / url(key)).write_text(bust(page(i, key, title, nav)))
    (OUT / ".nojekyll").write_text("")
    print(f"{len(PAGES)} pages built in {OUT}")


if __name__ == "__main__":
    main()

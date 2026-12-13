"""Draw every wiki figure as an SVG in site/dist.

Each figure is one function, with its data at the top. Change the data,
push, and the GitHub Action redraws the figure.
"""
import pathlib
import textwrap

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

OUT = pathlib.Path(__file__).resolve().parent / "site" / "dist"

NAVY, INK, MUTED = "#203e50", "#233842", "#536d75"
SAGE, GRID, PALE = "#e9eeec", "#d5e1de", "#f0f4f2"
ROSE, PLUM, GREEN = "#ad7981", "#704857", "#71958d"
PLUS, MINUS = ("#cfe3d6", "#2d6a4f"), ("#f1d4d6", "#8a2c3a")
PHASE = [NAVY, "#3f7f8c", ROSE, GREEN]

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "font.size": 11,
    "text.color": INK,
    "axes.edgecolor": GRID,
    "axes.labelcolor": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def canvas(w, h):
    """A blank figure whose data units are inches."""
    fig = plt.figure(figsize=(w, h))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text, fc=SAGE, color=INK, fs=10, weight="normal", ha="center", ec="none"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.08",
                                fc=fc, ec=ec, lw=1.2))
    tx = x + w / 2 if ha == "center" else x + 0.14
    ax.text(tx, y + h / 2, text, ha=ha, va="center", fontsize=fs, color=color,
            weight=weight, linespacing=1.3)


def arrow(ax, p, q, color=MUTED, ls="-", rad=0.0, lw=1.4):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(
        arrowstyle="-|>", color=color, lw=lw, linestyle=ls, shrinkA=0, shrinkB=0,
        mutation_scale=13, connectionstyle=f"arc3,rad={rad}"))


def line(ax, xs, ys):
    ax.plot(xs, ys, color=MUTED, lw=1.2, solid_capstyle="butt")


def save(fig, name):
    fig.savefig(OUT / name, format="svg", bbox_inches="tight", pad_inches=0.1, facecolor="white")
    plt.close(fig)


def wrap(text, n):
    return "\n".join(textwrap.wrap(text, n))


# (c) Team charter: role assignments
def roles():
    roles = [
        ("Team lead · systems & budget manager",
         "Requirement IDs, schedule, dated decisions, procurement ledger, contingency"),
        ("Hardware & testing lead",
         "Belt fit and condition, one-channel-at-a-time tests, failures kept with passes"),
        ("Software & documentation lead",
         "Interface contract, VR panel, recovery demo, consistent units across the wiki"),
    ]
    fig, ax = canvas(12, 3.4)
    ax.add_patch(Circle((1.35, 1.7), 1.0, fc=NAVY))
    ax.text(1.35, 1.82, "WX", ha="center", va="center", fontsize=26, color="white", family="serif")
    ax.text(1.35, 1.22, "Weihan Xu", ha="center", va="center", fontsize=10.5, color="white", weight="bold")
    for i, (title, duty) in enumerate(roles):
        y = 2.45 - i * 1.0
        line(ax, [2.35, 3.0], [1.7, y + 0.4])
        ax.add_patch(FancyBboxPatch((3.0, y), 8.8, 0.8, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc=PALE, ec="none"))
        ax.add_patch(Rectangle((3.0, y), 0.09, 0.8, fc=PHASE[i], ec="none"))
        ax.text(3.3, y + 0.53, title, fontsize=11.5, weight="bold", va="center", color=NAVY)
        ax.text(3.3, y + 0.24, duty, fontsize=10, va="center", color=INK)
    save(fig, "fig-roles.svg")


# One-month schedule shared by the charter and plan figures.
# Working days D1-D20 (4 weeks x 5 days); (code, name, first day, last day, hours, phase)
PACKAGES = [
    ("1.1", "Scenario & stakeholders", 1, 2, 4, 0), ("1.2", "Requirements baseline", 2, 4, 5, 0),
    ("2.1", "Trade study & interfaces", 4, 6, 6, 1), ("2.2", "Sensors & link checks", 1, 7, 6, 1),
    ("3.1", "Sensor adapters & replay", 6, 10, 10, 2), ("3.2", "Estimator & VR display", 8, 12, 10, 2),
    ("3.3", "Integrated session", 11, 14, 8, 2), ("4.1", "Test readiness", 13, 15, 5, 3),
    ("4.2", "Verification & validation", 15, 18, 11, 3), ("4.3", "Demo, wiki & handover", 18, 20, 7, 3),
]
PHASES = ["1  Project definition", "2  Architecture", "3  Implementation", "4  Evidence & delivery"]
RESERVE = 8
GATES = [  # (day, name, what is done by then)
    (4, "SRR", "Requirements, acceptance measures and equipment requests frozen"),
    (7, "PDR", "Concept chosen from the trade study; both sensors stream to the PC"),
    (11, "CDR", "Interfaces, estimator and fault behaviour frozen"),
    (15, "Test release", "Bench dry run and stop drill passed; volunteer tests may start"),
    (20, "Final review", "Demo, wiki and verification matrix: every row pass, fail or untested"),
]
DAYS = 20


def week_hours():
    h = [0.0] * 4
    for *_, d0, d1, hrs, _ in PACKAGES:
        for d in range(d0, d1 + 1):
            h[(d - 1) // 5] += hrs / (d1 - d0 + 1)
    return [round(x) for x in h]


# (c) Team charter: milestones on the one-month line
def milestones():
    W, H = 12, 4.8
    fig, ax = canvas(W, H)
    x = lambda d: 0.5 + (d - 1) * (W - 1.0) / (DAYS - 1)
    for k in range(4):
        ax.add_patch(Rectangle((x(5 * k + 1) - 0.27, 1.62), x(5 * k + 5) - x(5 * k + 1) + 0.54, 0.95,
                               fc=PALE if k % 2 == 0 else "white", ec="none"))
        ax.text((x(5 * k + 1) + x(5 * k + 5)) / 2, 1.7, f"Week {k + 1}", ha="center", va="bottom",
                fontsize=9.5, weight="bold", color=MUTED)
    ax.plot([x(1), x(DAYS)], [2.3, 2.3], color=GRID, lw=6, solid_capstyle="round")
    for d in range(1, DAYS + 1):
        ax.text(x(d), 2.12, f"D{d}", ha="center", va="top", fontsize=8, color=MUTED)
    for i, (d, name, done) in enumerate(GATES):
        up = i % 2 == 0
        ax.plot(x(d), 2.3, marker="D", ms=13, color=PHASE[i] if i < 4 else PLUM)
        y = 2.95 if up else 0.0
        ax.plot([x(d), x(d)], [2.45 if up else 1.62, y if up else y + 1.2], color=GRID, lw=1.2)
        bx = min(max(x(d) - 1.15, 0.0), W - 2.3)
        ax.add_patch(FancyBboxPatch((bx, y), 2.3, 1.2, boxstyle="round,pad=0,rounding_size=0.08",
                                    fc="white", ec=GRID, lw=1.2))
        ax.text(bx + 1.15, y + 1.0, f"{name}  ·  Day {d}", ha="center", va="center", fontsize=10.5,
                weight="bold", color=NAVY)
        ax.text(bx + 1.15, y + 0.78, wrap(done, 30), ha="center", va="top", fontsize=9, color=INK, linespacing=1.3)
    save(fig, "fig-milestones.svg")


# (d) Project plan: work breakdown structure
def wbs():
    W, H = 12, 5.0
    fig, ax = canvas(W, H)
    total = sum(p[4] for p in PACKAGES)
    box(ax, W / 2 - 2.1, 4.3, 4.2, 0.62, f"Stillframe VR prototype · 4 weeks\n{total} h scheduled + {RESERVE} h reserve",
        fc=NAVY, color="white", fs=11, weight="bold")
    cw = 2.75
    xs = [0.15 + i * (cw + 0.2) for i in range(4)]
    line(ax, [W / 2, W / 2], [4.3, 3.95])
    line(ax, [xs[0] + cw / 2, xs[-1] + cw / 2], [3.95, 3.95])
    for i, name in enumerate(PHASES):
        kids = [p for p in PACKAGES if p[5] == i]
        x = xs[i]
        line(ax, [x + cw / 2] * 2, [3.95, 3.7])
        box(ax, x, 3.1, cw, 0.6, f"{name}\n{sum(k[4] for k in kids)} h", fc=PHASE[i], color="white",
            fs=10.5, weight="bold")
        ys = [2.35 - j * 0.72 for j in range(len(kids))]
        line(ax, [x + 0.18] * 2, [3.1, ys[-1] + 0.29])
        for y, (code, label, d0, d1, h, _) in zip(ys, kids):
            line(ax, [x + 0.18, x + 0.35], [y + 0.29] * 2)
            box(ax, x + 0.35, y, cw - 0.35, 0.58, f"{code}  {label}\n{h} h · D{d0}–D{d1}", fs=9.5)
    save(fig, "fig-wbs.svg")


# (d) Project plan: Gantt chart by working day, with review gates
def gantt():
    n = len(PACKAGES)
    fig, ax = plt.subplots(figsize=(12, 5.6))
    for k, h in enumerate(week_hours()):
        ax.axvspan(5 * k + 0.5, 5 * k + 5.5, color=PALE if k % 2 == 0 else "white", zorder=0)
        ax.text(5 * k + 3, -1.0, f"Week {k + 1} · {h} h", ha="center", va="top", fontsize=10.5,
                weight="bold", color=MUTED)
    for i, (code, name, d0, d1, _, g) in enumerate(PACKAGES):
        ax.barh(n - 1 - i, d1 - d0 + 1, left=d0 - 0.5, height=0.62, color=PHASE[g], zorder=2)
    ax.set_yticks(range(n))
    ax.set_yticklabels([f"{p[0]} {p[1]}" for p in PACKAGES][::-1], fontsize=10.5, color=INK)
    ax.set_xticks(range(1, DAYS + 1))
    ax.set_xticklabels([f"D{d}" for d in range(1, DAYS + 1)], fontsize=8.5)
    ax.set_xlim(0.5, DAYS + 0.5)
    ax.set_ylim(-0.6, n + 0.1)
    for d, label, _ in GATES:
        ax.axvline(d, color=PLUM, lw=1.1, ls=(0, (3, 3)), zorder=1)
        ax.plot(d, n - 0.1, marker="D", color=PLUM, ms=8, clip_on=False, zorder=3)
        ax.text(d, n + 0.35, label, ha="center", va="bottom", fontsize=9.5, color=PLUM, weight="bold")
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    save(fig, "fig-gantt.svg")


# (e) Stakeholder analysis: influence / interest grid
def stakeholders():
    # (label, interest 0-4, influence 0-4): Low ≈ 0.6, Medium ≈ 1.4, High ≈ 3
    pts = [
        ("Teaching team\n(customer)", 3.3, 3.45), ("VR user / volunteer", 2.55, 3.0),
        ("Student designer", 3.3, 2.45), ("Session operator", 3.2, 1.45),
        ("Lab equipment\ncustodian", 1.0, 3.35), ("Lab supervisor /\ndata contact", 1.0, 2.6),
        ("Sensor vendors", 0.6, 1.35), ("Future maintainer", 1.3, 0.6),
    ]
    quads = [(0, 2, "#e7ecef", "Keep satisfied"), (2, 2, "#ecdcdf", "Manage closely"),
             (0, 0, PALE, "Monitor"), (2, 0, "#dfe9e6", "Keep informed")]
    fig, ax = plt.subplots(figsize=(8.5, 6.2))
    for x, y, c, label in quads:
        ax.add_patch(Rectangle((x, y), 2, 2, fc=c, ec="white", lw=3))
        ax.text(x + 0.12, y + 1.86, label, fontsize=12, weight="bold", color=MUTED, va="top")
    for label, x, y in pts:
        ax.plot(x, y, "o", ms=9, color=NAVY)
        right = x > 2.95
        ax.text(x + (-0.13 if right else 0.13), y, label, ha="right" if right else "left",
                va="center", fontsize=10.5)
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 4)
    ax.set_xticks([0.3, 3.7])
    ax.set_xticklabels(["Low", "High"])
    ax.set_yticks([0.3, 3.7])
    ax.set_yticklabels(["Low", "High"])
    ax.tick_params(length=0)
    ax.set_xlabel("Interest in the outcome  →", fontsize=11.5)
    ax.set_ylabel("Influence over decisions  →", fontsize=11.5)
    save(fig, "fig-stakeholders.svg")


# (f) Requirements: L0 mission → L1 system requirements
def requirements():
    missions = [
        ("M1  Show independent HR and\nbreathing-rate estimates", [0, 1, 2, 3]),
        ("M2  Show each channel's status,\nincluding sensor loss", [3, 4, 5]),
        ("M3  Wearer controls participation\nand what is kept", [6, 7, 8]),
    ]
    reqs = [
        ("R1  HR error ≤ 5 beats/min (MAE vs ECG)", "performance", False),
        ("R2  Breathing-rate error ≤ 2 breaths/min (MAE)", "performance", False),
        ("R3  Valid reading ≥ 90 % of seconds after warm-up", "availability", False),
        ("R4  1 Hz updates; first readings by 31 s", "functional", True),
        ("R5  Lost channel cleared ≤ 3 s; other keeps updating", "integrity", True),
        ("R6  Own label, unit and status for each channel", "interface", True),
        ("R7  One-click End: values hidden, capture stops ≤ 2 s", "user control", True),
        ("R8  Data kept in memory, sent over loopback only", "privacy", False),
        ("R9  20 min on internal batteries; tool-free strap release", "physical", False),
    ]
    W, H = 12, 7.0
    fig, ax = canvas(W, H)
    ry = [6.15 - 0.7 * i for i in range(len(reqs))]
    ax.text(4.55, 6.72, "L0 mission", ha="center", fontsize=11, weight="bold", color=MUTED)
    ax.text(6.75, 6.72, "L1 system requirements   (green = functional, rose = non-functional)",
            fontsize=11, weight="bold", color=MUTED)
    box(ax, 0.05, 2.6, 2.55, 1.5, "Mission\nCheck HR and breathing\nrate in seated VR, see\nwhen a reading is lost,\n"
        "stop at any time", fc=NAVY, color="white", fs=10)
    for text, idx in missions:
        yc = sum(ry[i] for i in idx) / len(idx) + 0.26
        box(ax, 3.1, yc - 0.45, 2.9, 0.9, text, fc=PALE, fs=9.8, ha="left")
        arrow(ax, (2.6, 3.35), (3.1, yc))
        for i in idx:
            arrow(ax, (6.0, yc), (6.75, ry[i] + 0.26))
    for y, (text, kind, functional) in zip(ry, reqs):
        box(ax, 6.75, y, 5.2, 0.52, text, fc=PLUS[0] if functional else MINUS[0], fs=10, ha="left")
        ax.text(11.85, y + 0.26, kind, ha="right", va="center", fontsize=8.5, color=MUTED, style="italic")
    save(fig, "fig-requirements.svg")


# (g) CONOPS: one seated session, wearer and system lanes
def conops():
    phases = [
        ("1  Prepare", "Operator starts the app and selects the two labelled sensors",
         "Each channel shows its own connection state"),
        ("2  Acquire", "Wearer sits, fits both belts, breathes normally",
         "HR appears; breathing shows “Collecting” for 30 s"),
        ("3  Observe", "Glances at the panel while turning head gently",
         "Both rates with units, updated every second"),
        ("4  Recover", "A belt slips or a sensor is switched off",
         "Affected number becomes a dash within 3 s; the other continues"),
        ("5  End", "Wearer selects End or asks the operator",
         "Capture stops, buffers cleared, help removing the gear"),
    ]
    W, H = 12, 4.9
    fig, ax = canvas(W, H)
    box(ax, 0.0, 1.95, 1.2, 1.4, "Wearer /\noperator", fc="white", fs=10, weight="bold", color=MUTED)
    box(ax, 0.0, 0.35, 1.2, 1.4, "System", fc="white", fs=10, weight="bold", color=MUTED)
    cw, step = 1.95, 2.13
    for i, (name, person, system) in enumerate(phases):
        x = 1.35 + i * step
        box(ax, x, 3.55, cw, 0.6, name, fc=PLUM if i == 3 else NAVY, color="white", fs=11, weight="bold")
        box(ax, x, 1.95, cw, 1.4, wrap(person, 22), fc=PALE, fs=9.5)
        box(ax, x, 0.35, cw, 1.4, wrap(system, 22), fc="#dfe9e6", fs=9.5)
        if i:
            arrow(ax, (x - step + cw, 3.85), (x, 3.85))
    xr, xo = 1.35 + 3 * step + cw / 2, 1.35 + 2 * step + cw / 2
    arrow(ax, (xr, 4.15), (xo, 4.15), color=PLUM, ls="--", rad=0.45)
    ax.text((xr + xo) / 2, 4.68, "refit or reconnect", ha="center", fontsize=9.5, color=PLUM)
    save(fig, "fig-conops.svg")


# (h) Pugh matrix against datum B
def pugh():
    concepts = ["A\nCommercial force belt", "B  (datum)\nCustom stretch belt", "C\nH10 accelerometer only"]
    rows = [
        ("Respiration measurement readiness", ["+", "=", "−"]),
        ("Integration & verification effort", ["+", "=", "−"]),
        ("Sensor cost", ["−", "=", "+"]),
        ("Wearable pieces to fit", ["=", "=", "+"]),
    ]
    W, H = 11, 3.9
    fig, ax = canvas(W, H)
    x0, cw, rh = 3.6, 2.35, 0.5
    top = H - 0.85
    for j, c in enumerate(concepts):
        box(ax, x0 + j * (cw + 0.1), top, cw, 0.75, c, fc=NAVY, color="white", fs=10, weight="bold")
    for i, (crit, signs) in enumerate(rows + [("Net score  (pluses − minuses)", None)]):
        y = top - 0.1 - (i + 1) * (rh + 0.08)
        net = signs is None
        ax.text(x0 - 0.15, y + rh / 2, crit, ha="right", va="center", fontsize=10.5, weight="bold" if net else "normal")
        for j in range(3):
            if net:
                col = [s[j] for _, s in rows]
                v = col.count("+") - col.count("−")
                box(ax, x0 + j * (cw + 0.1), y, cw, rh, f"{v:+d}" if v else "0", fc="white", ec=GRID, fs=13, weight="bold")
            else:
                s = signs[j]
                fc, fg = PLUS if s == "+" else MINUS if s == "−" else ("#eceeed", MUTED)
                box(ax, x0 + j * (cw + 0.1), y, cw, rh, s, fc=fc, color=fg, fs=16, weight="bold")
    save(fig, "fig-pugh.svg")


# (h) Weighted utility and sensitivity to the cost weight
def utility():
    names = ["A  Commercial belt", "B  Custom belt", "C  Accelerometer"]
    attrs = [  # (attribute, weight, utility of A, B, C)
        ("Respiration readiness", 0.50, [3 / 3, 2 / 3, 1 / 3]),
        ("Integration labour", 0.25, [(20 - 5) / 20, (20 - 12) / 20, (20 - 14) / 20]),
        ("Sensor cost", 0.15, [(300 - 253.95) / 200, (300 - 164.95) / 200, (300 - 104.95) / 200]),
        ("Wearable pieces", 0.10, [0, 0, 1]),
    ]
    colors = [NAVY, "#3f7f8c", ROSE, "#c9b48a"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(12.5, 4.3), gridspec_kw={"width_ratios": [1.25, 1]})
    left = np.zeros(3)
    for (name, w, u), c in zip(attrs, colors):
        v = w * np.array(u)
        a1.barh(range(3)[::-1], v, left=left, color=c, height=0.6, label=f"{name}  (w = {w:.2f})")
        left += v
    for k, tot in enumerate(left):
        a1.text(tot + 0.01, 2 - k, f"{tot:.3f}", va="center", fontsize=12, weight="bold", color=INK)
    a1.set_yticks(range(3)[::-1])
    a1.set_yticklabels(names, fontsize=11, color=INK)
    a1.set_xlim(0, 0.85)
    a1.set_xlabel("Weighted utility")
    a1.tick_params(length=0)
    a1.legend(loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=2, frameon=False, fontsize=9.5)

    c = np.linspace(0, 0.8, 161)
    cost = attrs[2]
    for k, (name, col) in enumerate(zip(names, [NAVY, MUTED, ROSE])):
        rest = sum(w * u[k] for n, w, u in attrs if n != cost[0])
        y = (1 - c) / 0.85 * rest + c * cost[2][k]
        a2.plot(c, y, color=col, lw=2.4)
        a2.text(0.81, y[-1], name.split()[0], va="center", fontsize=12, weight="bold", color=col)
    rest = [sum(w * u[k] for n, w, u in attrs if n != cost[0]) for k in range(3)]
    cx = (rest[0] - rest[2]) / 0.85 / ((cost[2][2] - cost[2][0]) + (rest[0] - rest[2]) / 0.85)
    cy = (1 - cx) / 0.85 * rest[0] + cx * cost[2][0]
    a2.axvline(0.15, color=GRID, lw=1.5)
    a2.text(0.16, 0.86, "chosen\nweight 0.15", fontsize=9.5, color=MUTED, va="top")
    a2.plot(cx, cy, "o", color=PLUM, ms=8)
    a2.annotate(f"C overtakes A\nat c ≈ {cx:.3f}", (cx, cy), (cx + 0.08, cy + 0.15), fontsize=10, color=PLUM,
                arrowprops=dict(arrowstyle="-", color=PLUM))
    a2.set_xlim(0, 0.88)
    a2.set_ylim(0.3, 0.9)
    a2.set_xlabel("Cost weight c  (other weights rescaled)")
    a2.set_ylabel("Weighted utility")
    a2.grid(color=GRID, lw=0.7)
    a2.tick_params(length=0)
    fig.tight_layout(w_pad=3)
    save(fig, "fig-utility.svg")


# (i) System design: breathing-rate estimator on a synthetic window
def breathing():
    steps = ["30 s belt-force\nwindow, 10 Hz", "Quality gate\n≥ 90 % samples,\nno gap > 1 s",
             "Remove trend,\nsmooth 0.5 s", "Peaks ≥ 1.8 s\napart, above\nnoise floor", "60 ÷ median\npeak interval"]
    rng = np.random.default_rng(4)
    t = np.arange(0, 30, 0.1)
    rate = 14 / 60 * (1 + 0.06 * np.sin(2 * np.pi * t / 23))
    raw = 12 + 2.0 * np.sin(2 * np.pi * np.cumsum(rate) * 0.1) + 0.04 * t + rng.normal(0, 0.25, t.size)
    d = raw - np.polyval(np.polyfit(t, raw, 1), t)
    s = np.convolve(d, np.ones(5) / 5, mode="same")
    thr = 0.35 * (np.percentile(s, 95) - np.percentile(s, 5))
    peaks = [i for i in range(5, t.size - 5)
             if s[i] == s[max(0, i - 9):i + 10].max() and s[i] - s[max(0, i - 15):i + 16].min() > thr]
    iv = np.diff(t[peaks])
    rr = 60 / np.median(iv)

    fig = plt.figure(figsize=(12, 5.6))
    top = fig.add_axes([0, 0.72, 1, 0.28])
    top.set_xlim(0, 12)
    top.set_ylim(0, 1.5)
    top.axis("off")
    for i, st in enumerate(steps):
        x = 0.1 + i * 2.4
        box(top, x, 0.15, 2.0, 1.2, st, fc=NAVY if i in (0, 4) else PALE, color="white" if i in (0, 4) else INK, fs=10)
        if i:
            arrow(top, (x - 0.4, 0.75), (x, 0.75))
    ax = fig.add_axes([0.06, 0.1, 0.93, 0.55])
    ax.plot(t, raw - raw.mean(), color="#b9c7c4", lw=1, label="raw force")
    ax.plot(t, s, color=NAVY, lw=2.2, label="detrended + smoothed")
    ax.plot(t[peaks], s[peaks], "o", color=ROSE, ms=8)
    for a, b, v in zip(peaks, peaks[1:], iv):
        ax.annotate("", (t[b], s[b] + 0.55), (t[a], s[a] + 0.55),
                    arrowprops=dict(arrowstyle="<->", color=MUTED, lw=0.9, shrinkA=0, shrinkB=0))
        ax.text((t[a] + t[b]) / 2, max(s[a], s[b]) + 0.7, f"{v:.1f} s", ha="center", fontsize=9, color=MUTED)
    ax.text(0.2, -3.3, f"Synthetic signal  ·  {len(peaks)} peaks  ·  60 ÷ {np.median(iv):.2f} s = {rr:.1f} breaths/min",
            fontsize=11.5, weight="bold", color=PLUM)
    ax.set_xlim(0, 30)
    ax.set_ylim(-3.6, 3.8)
    ax.set_xlabel("Time in window (s)")
    ax.set_ylabel("Belt force, centred (N)")
    ax.legend(loc="upper right", frameon=False, ncol=2, fontsize=9.5, bbox_to_anchor=(1, 1.12))
    ax.tick_params(length=0)
    save(fig, "fig-breathing.svg")


# (i) System design: what the headset shows for each channel
def states():
    W, H = 12, 4.9
    fig, ax = canvas(W, H)
    boxes = {
        "conn": (0.2, 3.1, 2.5, 0.95, "Connecting\nsearching for the sensor", "#e7ecef"),
        "coll": (3.55, 3.1, 2.5, 0.95, "Collecting\n“Collecting” shown", PALE),
        "valid": (6.9, 3.1, 2.5, 0.95, "Valid\nnumber + unit shown", PLUS[0]),
        "stale": (6.9, 0.6, 2.5, 0.95, "Stale / unavailable\ndash + reason shown", MINUS[0]),
        "end": (10.0, 1.75, 1.95, 1.2, "Ended\nvalues hidden,\nbuffers cleared", "#dcd3e0"),
    }
    for x, y, w, h, text, fc in boxes.values():
        box(ax, x, y, w, h, text, fc=fc, fs=10)
    arrow(ax, (2.7, 3.575), (3.55, 3.575))
    ax.text(3.125, 4.2, "sensor selected,\nfirst data", ha="center", fontsize=9, color=MUTED)
    arrow(ax, (6.05, 3.575), (6.9, 3.575))
    ax.text(6.47, 4.2, "HR: fresh valid packet\nRR: 30 s window passes the gate", ha="center", fontsize=9, color=MUTED)
    arrow(ax, (8.15, 3.1), (8.15, 1.55), color=PLUM)
    ax.text(8.3, 2.33, "no data 2.5 s\nor quality fails", fontsize=9, color=PLUM, va="center")
    arrow(ax, (6.9, 1.075), (4.8, 3.1), rad=-0.25)
    ax.text(4.3, 1.55, "reconnect or refit:\nhistory reset", fontsize=9, color=MUTED, ha="center")
    arrow(ax, (9.4, 3.575), (10.97, 2.95), rad=-0.2)
    arrow(ax, (9.4, 1.075), (10.97, 1.75), rad=0.2)
    ax.text(10.97, 0.95, "End selected\n(from any state, ≤ 2 s)", ha="center", va="top", fontsize=9, color=MUTED)
    save(fig, "fig-states.svg")


# (j) Test plan: which test verifies which requirement
def trace():
    reqs = ["R1  HR accuracy", "R2  Breathing-rate accuracy", "R3  Coverage ≥ 90 %", "R4  1 Hz, first reading ≤ 31 s",
            "R5  Fault cleared ≤ 3 s", "R6  Labels, units, status", "R7  One-click End ≤ 2 s",
            "R8  Privacy: memory + loopback", "R9  Battery 20 min, strap release"]
    tests = ["T1\nBench &\nphysical", "T2\nSignal\nreplay", "T3\nFault\ninjection", "T4\nReference\nagreement",
             "T5\nTask\nvalidation", "T6\nPrivacy\ninspection"]
    m = {0: [3], 1: [3], 2: [3], 3: [1, 2], 4: [2], 5: [2, 4], 6: [4], 7: [5], 8: [0]}
    W, H = 10.5, 6.2
    fig, ax = canvas(W, H)
    x0, cw, rh = 3.7, 1.1, 0.5
    for j, tname in enumerate(tests):
        box(ax, x0 + j * cw + 0.04, H - 1.05, cw - 0.08, 0.95, tname, fc=NAVY, color="white", fs=9.5)
    for i, r in enumerate(reqs):
        y = H - 1.2 - (i + 1) * rh
        if i % 2 == 0:
            ax.add_patch(Rectangle((0, y), x0 + 6 * cw, rh, fc=PALE, ec="none"))
        ax.text(0.1, y + rh / 2, r, va="center", fontsize=10.5)
        for j in m[i]:
            ax.add_patch(Circle((x0 + j * cw + cw / 2, y + rh / 2), 0.15, fc=ROSE))
    save(fig, "fig-trace.svg")


# (k) FMEA: risk priority before and after each control
def fmea():
    modes = [
        ("Stale rate looks current after BLE loss", 48, 8), ("Loose belt or motion → false breaths", 48, 18),
        ("Clock drift corrupts the test result", 36, 12), ("Vendor change or late loan blocks work", 36, 16),
        ("Sole contributor unavailable", 36, 16), ("Wrong nearby sensor paired", 32, 8),
        ("Identifying traces leak into repo or slides", 32, 8), ("Late change request after design freeze", 27, 6),
        ("Participant discomfort or wish to stop", 20, 5),
    ]
    fig, ax = plt.subplots(figsize=(11, 5.2))
    n = len(modes)
    for i, (name, before, after) in enumerate(modes):
        y = n - 1 - i
        ax.plot([after, before], [y, y], color=GRID, lw=5, solid_capstyle="round", zorder=1)
        ax.plot(before, y, "o", color=ROSE, ms=11, zorder=2)
        ax.plot(after, y, "o", color=GREEN, ms=11, zorder=2)
        ax.text(before + 1.6, y, str(before), va="center", fontsize=10, color=PLUM)
        ax.text(after - 1.6, y, str(after), va="center", ha="right", fontsize=10, color=GREEN)
    ax.text(48, n - 0.25, "before", ha="center", fontsize=10, color=PLUM, weight="bold")
    ax.text(8, n - 0.25, "after control", ha="center", fontsize=10, color=GREEN, weight="bold")
    ax.set_yticks(range(n))
    ax.set_yticklabels([m[0] for m in modes][::-1], fontsize=10.5, color=INK)
    ax.set_xlim(0, 54)
    ax.set_ylim(-0.6, n + 0.1)
    ax.set_xlabel("Risk priority number  (severity × occurrence × detection, each 1–5)")
    ax.grid(axis="x", color=GRID, lw=0.7)
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    save(fig, "fig-fmea.svg")


FIGURES = [roles, milestones, wbs, gantt, stakeholders, requirements, conops, pugh, utility, breathing, states, trace, fmea]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for f in FIGURES:
        f()
    print(f"{len(FIGURES)} figures written to {OUT}")

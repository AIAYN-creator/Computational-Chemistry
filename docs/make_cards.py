"""Builds the "featured findings" cards of the main README (docs/cards/).

Usage (from the repository root):  python docs/make_cards.py
Every number and every curve comes from the data files of the sessions.
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
S02 = ROOT / "sessions/02-hartree-fock"
S03 = ROOT / "sessions/03-geometries-and-conformers"
S04 = ROOT / "sessions/04-sn2-reaction"
S08 = ROOT / "sessions/08-molecular-dynamics"
OUT = ROOT / "docs/cards"
OUT.mkdir(exist_ok=True)

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK_2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
SURFACE, CARD = "#fafaf8", "#ffffff"
R_KJ = 8.314462618e-3  # kJ mol-1 K-1
HARTREE_TO_EV, HARTREE_TO_KCAL = 27.211386, 627.5095

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.size": 10,
    "axes.edgecolor": INK_2,
    "axes.labelcolor": INK_2,
    "axes.grid": True,
    "grid.color": GRID,
    "grid.linewidth": 0.6,
    "xtick.color": INK_2,
    "ytick.color": INK_2,
    "xtick.direction": "in",
    "ytick.direction": "in",
    "xtick.labelsize": 8,
    "ytick.labelsize": 8,
    "savefig.dpi": 200,
})


def card(number, unit, title, caption, tag, draw, name):
    """One card: big number and text on the left, a small plot on the right."""
    fig = plt.figure(figsize=(6.4, 3.0), facecolor=CARD)
    fig.text(0.05, 0.86, tag, fontsize=8, color=INK_2, fontweight="bold")
    big = fig.text(0.05, 0.56, number, fontsize=34, color=BLUE, va="baseline")
    # Place the unit right after the number, measuring its real width
    fig.canvas.draw()
    box = big.get_window_extent().transformed(fig.transFigure.inverted())
    fig.text(box.x1 + 0.012, 0.56, unit, fontsize=13, color=BLUE, va="baseline")
    fig.text(0.05, 0.43, title, fontsize=11.5, color=INK, va="top", wrap=True)
    fig.text(0.05, 0.10, caption, fontsize=8.3, color=INK_2, va="bottom", linespacing=1.4)
    ax = fig.add_axes([0.58, 0.17, 0.38, 0.66])
    ax.set_facecolor(SURFACE)
    draw(ax)
    fig.savefig(OUT / name, facecolor=CARD)
    plt.close(fig)
    print("Written", OUT / name)


# --- 1. RHF cannot break H2 (Session 02, Ex. 6) ------------------------------
def card_rhf():
    rhf = np.loadtxt(S02 / "ex6-rhf-vs-uhf/h2_rhf.dat", skiprows=1)
    uhf = np.loadtxt(S02 / "ex6-rhf-vs-uhf/h2_uhfmix.dat", skiprows=1)
    rhf, uhf = rhf[np.argsort(rhf[:, 0])], uhf[np.argsort(uhf[:, 0])]
    error = rhf[-1, 1] * HARTREE_TO_EV

    def draw(ax):
        ax.axhline(0, color=INK_2, lw=0.8, ls=":")
        ax.plot(rhf[:, 0], rhf[:, 1], color=BLUE, lw=1.8, label="RHF")
        ax.plot(uhf[:, 0], uhf[:, 1], color=ORANGE, lw=1.8, ls="--", label="UHF")
        ax.annotate("", xy=(9.6, rhf[-1, 1]), xytext=(9.6, 0),
                    arrowprops={"arrowstyle": "<->", "color": INK, "lw": 1})
        ax.set_xlabel("H–H distance (Å)", fontsize=8)
        ax.set_ylabel("ΔE (hartree)", fontsize=8)
        ax.legend(fontsize=7.5, loc="center right", frameon=False)

    card(f"{error:.1f}", "eV", "Restricted Hartree–Fock\ncannot break a bond",
         "At 10 Å, RHF keeps H₂ 50 % ionic and\nends far above two H atoms. UHF fixes\nit, at the price of spin contamination.",
         "SESSION 02 · REPORT", draw, "card_rhf.png")


# --- 3. The gauche population of 1,2-dichloroethane (Session 03 report) ------
def card_gauche():
    rows = [l.split() for l in (S03 / "ex6-conformer-thermochemistry/thermo.txt")
            .read_text().splitlines()[1:]]
    data = {r[0]: float(r[4]) for r in rows}
    R, T = 1.987204e-3, 298.15
    pops = {}
    for level, suffix in (("HF", ""), ("B3LYP", "_b3lyp")):
        dG = (data["gauche" + suffix] - data["trans" + suffix]) * HARTREE_TO_KCAL
        K = 2 * np.exp(-dG / (R * T))
        pops[level] = 100 * K / (1 + K)
    K_exp = 2 * np.exp(-1.1 / (R * T))
    pops["Exp."] = 100 * K_exp / (1 + K_exp)

    def draw(ax):
        x = np.arange(3)
        bars = ax.bar(x, list(pops.values()), width=0.6, color=[BLUE, ORANGE, SURFACE],
                      edgecolor=[BLUE, ORANGE, INK_2], lw=1.3, zorder=2)
        bars[2].set_hatch("///")
        for xi, p in zip(x, pops.values()):
            ax.text(xi, p + 0.8, f"{p:.0f} %", ha="center", fontsize=8, color=INK)
        ax.set_xticks(x, list(pops.keys()), fontsize=8)
        ax.set_ylim(0, 30)
        ax.set_ylabel("gauche at 298 K (%)", fontsize=8)
        ax.grid(axis="x", visible=False)

    card(f"{pops['HF']:.0f}", "%", "Gauche 1,2-dichloroethane:\na third of the real amount",
         "HF misses ΔH by 0.7 kcal/mol, and K is\nexponential. B3LYP closes only a third\nof the gap: correlation is not enough.",
         "SESSION 03 · REPORT", draw, "card_gauche.png")


# --- 4. A scan and an optimiser agree (Sessions 02 and 03) -------------------
def card_agreement():
    rows = [l.split() for l in (S02 / "ex3-bond-scans/results.txt").read_text().splitlines()[1:]]
    pts = np.array([(float(r), float(e)) for f, r, e in rows if f == "hfscan_631gdp.log"])
    pts = pts[np.argsort(pts[:, 0])]
    i = np.argmin(pts[:, 1])
    a, b, _ = np.polyfit(pts[i - 1:i + 2, 0], pts[i - 1:i + 2, 1], 2)
    r_scan = -b / (2 * a)
    r_opt = next(float(l.split()[2]) for l in (S03 / "ex1-optimized-geometries/results.txt")
                 .read_text().splitlines() if l.startswith("hf 631gss"))

    def draw(ax):
        rel = (pts[:, 1] - pts[:, 1].min()) * 1000
        ax.plot(pts[:, 0], rel, "o", color=BLUE, ms=4.5, label="S02: scan points")
        grid = np.linspace(pts[0, 0], pts[-1, 0], 200)
        fit = np.polyval(np.polyfit(pts[:, 0], pts[:, 1], 4), grid)
        ax.plot(grid, (fit - pts[:, 1].min()) * 1000, color=BLUE, lw=1, alpha=0.6)
        ax.axvline(r_opt, color=ORANGE, lw=1.8, label="S03: optimiser")
        ax.set_xlabel("H–F distance (Å)", fontsize=8)
        ax.set_ylabel("E − E$_{min}$ (mhartree)", fontsize=8)
        ax.legend(fontsize=7.5, frameon=False, loc="upper center")
        ax.set_ylim(top=ax.get_ylim()[1] * 1.5)

    card(f"{abs(r_scan - r_opt):.3f}", "Å", "Two methods, two sessions,\none bond length",
         f"Bond length of HF at HF/6-31G**:\n{r_scan:.4f} Å from a scan (Session 02),\n{r_opt:.4f} Å from an optimiser (Session 03).",
         "SESSIONS 02 + 03", draw, "card_agreement.png")


# --- 5. The anomeric effect in fluoromethanol (Session 03, Ex. 7) ------------
def card_anomeric():
    data = np.loadtxt(S03 / "ex7-fluoromethanol-rotation/scan.txt")
    phi, de = data[:, 0], (data[:, 1] - data[:, 1].min()) * HARTREE_TO_KCAL
    # Mirror the half turn, E(phi) = E(-phi), and smooth it with a cosine series
    both_phi, both_de = np.concatenate([phi, -phi]), np.concatenate([de, de])
    basis = lambda p: np.column_stack([np.cos(n * np.radians(p)) for n in range(6)])
    coef, *_ = np.linalg.lstsq(basis(both_phi), both_de, rcond=None)
    grid = np.linspace(-180, 180, 361)

    def draw(ax):
        ax.plot(grid, basis(grid) @ coef, color=BLUE, lw=1.8)
        ax.plot(both_phi, both_de, "o", color=BLUE, ms=3.5)
        ax.annotate("gauche", xy=(60, 0), xytext=(60, 1.6), ha="center", fontsize=7.5,
                    color=INK, arrowprops={"arrowstyle": "-", "color": INK_2, "lw": 0.8})
        ax.annotate("anti", xy=(180, de[-1]), xytext=(118, de[-1] + 0.7), ha="center",
                    fontsize=7.5, color=ORANGE,
                    arrowprops={"arrowstyle": "-", "color": INK_2, "lw": 0.8})
        ax.set_xlim(-190, 190)
        ax.set_ylim(-0.4, 6.6)
        ax.set_xticks([-180, 0, 180])
        ax.set_xlabel("H–O–C–F dihedral (°)", fontsize=8)
        ax.set_ylabel("ΔE (kcal/mol)", fontsize=8)

    card(f"{de[-1]:.1f}", "kcal/mol", "Anti is the worst\nconformer of fluoromethanol",
         "Sterics predict the opposite. At gauche,\nan O lone pair sits anti to C–F and\ndonates into σ*(C–F): the anomeric effect.",
         "SESSION 03 · EX. 7", draw, "card_anomeric.png")


# --- 6. The saddle point hidden by symmetry (Session 03, Ex. 8) --------------
def card_saddle():
    rows = [l.split() for l in (S03 / "ex8-glycine-conformers/glycine.txt")
            .read_text().splitlines()[1:]]
    e = {r[0]: float(r[1]) for r in rows}
    gap = {(c, m): (e[f"gly_{c}_{m}"] - e[f"gly_{c}_{m}_c1"]) * HARTREE_TO_KCAL
           for c in "BD" for m in ("hf", "b3lyp")}

    def draw(ax):
        x = np.arange(2)
        for k, (m, name, colour) in enumerate((("hf", "HF", BLUE), ("b3lyp", "B3LYP", ORANGE))):
            vals = [gap[(c, m)] for c in "BD"]
            ax.bar(x + (k - 0.5) * 0.36, vals, width=0.36, color=colour, label=name, zorder=2)
        ax.set_xticks(x, ["B: almost planar", "D: not planar"], fontsize=7.5)
        ax.set_ylim(0, 4.6)
        ax.set_ylabel("E(planar) − E(real min.)\n(kcal/mol)", fontsize=8)
        ax.legend(fontsize=7.5, frameon=False, loc="upper left")
        ax.grid(axis="x", visible=False)

    card(f"{gap[('D', 'hf')]:.1f}", "kcal/mol", "Imposed symmetry hid\na saddle point",
         "Planar glycine D had an imaginary mode,\nthe NH₂ group turning. Freed from the\nplane, it fell to the real, twisted minimum.",
         "SESSION 03 · EX. 8", draw, "card_saddle.png")


# --- 7. A transition state below the reactants (Session 04, Ex. 4) -----------
def card_double_well():
    def read(path):
        lines = (S04 / path).read_text().splitlines()
        return {l.split()[0]: float(l.split()[1]) for l in lines[1:]}   # column E
    ions = read("ex1-reactants-and-products/results.txt")
    complexes = read("ex2-ion-dipole-complexes/results.txt")
    ts = read("ex4-transition-state/results.txt")
    zero = ions["f_anion"] + ions["ch3cl"]
    y = [(v - zero) * HARTREE_TO_KCAL for v in (
        zero, complexes["f_ch3cl"], ts["ts_sn2"], complexes["ch3f_cl"], ions["cl_anion"] + ions["ch3f"])]

    def draw(ax):
        ax.axhline(0, color=INK_2, lw=0.8, ls=(0, (4, 3)))
        for k, yk in enumerate(y):
            ax.plot([k - 0.3, k + 0.3], [yk, yk], color=ORANGE if k == 2 else BLUE, lw=2.6,
                    solid_capstyle="butt", zorder=3)
            if k < 4:
                ax.plot([k + 0.3, k + 0.7], [yk, y[k + 1]], color=BLUE, lw=0.8, ls=":")
        ax.text(2, y[2] - 4, f"{y[2]:.1f}".replace("-", "−"), ha="center", va="top", fontsize=7.5,
                color=ORANGE)
        ax.text(4.3, 1.5, "reactants", ha="right", va="bottom", fontsize=7.5, color=INK_2)
        ax.set_xticks(range(5), ["R", "", "TS", "", "P"], fontsize=7.5)
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(-60, 8)
        ax.set_ylabel("ΔE (kcal/mol)", fontsize=8)
        ax.grid(axis="x", visible=False)

    card(f"{y[2]:.1f}".replace("-", "−"), "kcal/mol", "A transition state\nbelow the reactants",
         "F⁻ + CH₃Cl in the gas phase: a double well.\nThe barrier from the ion-dipole complex is\n3 kcal/mol, and there is no net barrier at all.",
         "SESSION 04 · EX. 4", draw, "card_double_well.png")


# --- 8. Water turns the double well into a barrier (Session 04, extra) ---------
def card_water():
    def read(path, column):
        lines = (S04 / path).read_text().splitlines()
        k = lines[0].split().index(column)
        # "-" marks a value a species does not have (the unfinished F- complex in water)
        return {l.split()[0]: float(l.split()[k]) for l in lines[1:] if l.split()[k] != "-"}
    ions = read("ex1-reactants-and-products/results.txt", "G")
    complexes = read("ex2-ion-dipole-complexes/results.txt", "G")
    ts = read("ex4-transition-state/results.txt", "G")
    wat = read("extra-water-pcm/results.txt", "G")
    rel = lambda values, zero: [(v - zero) * HARTREE_TO_KCAL for v in values]
    gas = rel((ions["f_anion"] + ions["ch3cl"], complexes["f_ch3cl"], ts["ts_sn2"], complexes["ch3f_cl"],
               ions["cl_anion"] + ions["ch3f"]), ions["f_anion"] + ions["ch3cl"])
    water = rel((wat["f_anion"] + wat["ch3cl"], wat["ts_sn2"], wat["cl_anion"] + wat["ch3f"]),
                wat["f_anion"] + wat["ch3cl"])

    def draw(ax):
        ax.axhline(0, color=INK_2, lw=0.8, ls=(0, (4, 3)))
        for xs, ys, colour, label in ((range(5), gas, BLUE, "gas"), ((0, 2, 4), water, ORANGE, "water")):
            xs = list(xs)
            for k, (x, y) in enumerate(zip(xs, ys)):
                ax.plot([x - 0.3, x + 0.3], [y, y], color=colour, lw=2.6, solid_capstyle="butt",
                        label=label if k == 0 else None, zorder=3)
            for (x1, y1), (x2, y2) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
                ax.plot([x1 + 0.3, x2 - 0.3], [y1, y2], color=colour, lw=0.8, ls=":")
        ax.set_xticks(range(5), ["R", "", "TS", "", "P"], fontsize=7.5)
        ax.set_xlim(-0.5, 4.5)
        ax.set_ylim(-52, 30)
        ax.set_ylabel("ΔG (kcal/mol)", fontsize=8)
        ax.legend(fontsize=7.5, frameon=False, loc="lower left")
        ax.grid(axis="x", visible=False)

    card(f"+{water[1]:.1f}", "kcal/mol", "Water turns the double well\ninto a barrier",
         "The same SN2 with a continuum solvent.\nF⁻ is solvated far more than the transition\nstate, where the charge is shared.",
         "SESSION 04 · REPORT", draw, "card_water.png")


# --- 9. CIS converges, to the wrong answer (Sessions 05-06, Ex. 6) ----------
def card_cis():
    rows = [l.split() for l in (ROOT / "sessions/05-06-excited-states/ex6-uv-vis-aldehydes/uv.dat")
            .read_text().splitlines()[1:]]
    lam = {(r[0], r[1]): float(r[2]) for r in rows}
    bases = ["3-21g", "6-31g*", "6-31+g*", "6-311+g*", "6-311++g**"]
    labels = ["3-21G", "6-31G*", "6-31+G*", "6-311+G*", "6-311++G**"]
    # Pentadienal is left out: its geometry was never optimised
    series = (("propenal", "propenal", 209, BLUE), ("butenal", "butenal", 221, ORANGE))
    cis = lambda mol: [lam[(mol, f"rcis=(nstates=5)/{b}")] for b in bases]
    gap = 209 - cis("propenal")[-1]

    def draw(ax):
        x = np.arange(len(bases))
        for mol, name, exp, colour in series:
            ax.plot(x, cis(mol), "o-", color=colour, ms=3.5, lw=1.6, label=name)
            ax.axhline(exp, color=colour, lw=0.9, ls=(0, (4, 3)))
        ax.text(0, 211, "experiment", fontsize=7.5, color=INK_2, va="bottom")
        ax.set_xticks(x, labels, fontsize=6.5, rotation=30)
        ax.set_ylim(150, 232)
        ax.set_ylabel(r"CIS $\lambda_\mathrm{max}$ (nm)", fontsize=8)
        ax.legend(fontsize=7.5, frameon=False, loc="center right")

    card(f"{gap:.0f}", "nm", "CIS converges,\nto the wrong answer",
         "From 3-21G to 6-311++G**, the π→π* band of\npropenal stops short of experiment. The basis\nis not the problem: CIS lacks correlation.",
         "SESSIONS 05–06 · EX. 6", draw, "card_cis.png")


# --- 10. The reaction field, not the dielectric constant (Session 07, Ex. 8) -
def card_axis():
    rows = np.loadtxt(ROOT / "sessions/07-solvent-effects/ex8-menshutkin/results.dat")
    eps, f, barrier = rows[:, 0], rows[:, 1], rows[:, 6]
    r2 = lambda x, y: 1 - ((y - np.polyval(np.polyfit(x, y, 1), x))**2).sum() / ((y - y.mean())**2).sum()

    def draw(ax):
        m, b = np.polyfit(f, barrier, 1)
        x = np.linspace(0, 0.5, 50)
        ax.plot(x, m * x + b, color=BLUE, lw=1.4)
        ax.plot(f, barrier, "o", color=BLUE, ms=4)
        ax.text(0.03, 29, f"against ε:  R² = {r2(eps, barrier):.2f}", fontsize=7.5, color=INK_2)
        ax.text(0.03, 31.5, f"against f(ε): R² = {r2(f, barrier):.2f}", fontsize=7.5, color=BLUE)
        ax.set_xlim(-0.02, 0.52)
        ax.set_ylim(25, 50)
        ax.set_xlabel(r"$f(\varepsilon) = (\varepsilon-1)/(2\varepsilon+1)$", fontsize=8)
        ax.set_ylabel(r"$\Delta G^\ddagger$ (kcal/mol)", fontsize=8)

    card(f"{r2(f, barrier):.2f}", "R²", "Same points,\na different axis",
         "The Menshutkin barrier saturates against ε,\nas the reaction field does. Against f(ε),\nwhich holds that saturation, it is a straight line.",
         "SESSION 07 · REPORT", draw, "card_axis.png")


# --- 11. The temperature noise is the canonical one (Session 08, Ex. 1) -------
def card_canonical():
    d = np.loadtxt(S08 / "ex1-water/energies.dat")
    T = d[d[:, 0] > 10, 3]                      # production: after 10 ps
    ndof = 9999                                 # DEGREES OF FREEDOM, from the NAMD log
    mean, width = T.mean(), T.mean() * np.sqrt(2 / ndof)

    def draw(ax):
        ax.hist(T, bins=22, density=True, color=BLUE, alpha=0.35, edgecolor=BLUE, lw=0.5)
        x = np.linspace(284, 316, 200)
        ax.plot(x, np.exp(-(x - mean) ** 2 / (2 * width ** 2)) / (width * np.sqrt(2 * np.pi)), color=INK, lw=1.4)
        ax.text(284.8, 0.075, "predicted\nwidth,\nnot fitted:\n" r"$\langle T\rangle\sqrt{2/N}$",
                fontsize=7, color=INK, va="top")
        ax.set_xlim(284, 316)
        ax.set_ylim(0, 0.105)
        ax.set_yticks([])
        ax.set_xlabel("T (K), 900 samples", fontsize=8)

    card(f"{ndof}", "degrees of freedom", "Temperature noise,\npredicted by N alone",
         f"1111 TIP3P waters, 100 ps at 300 K. Measured\nσT/⟨T⟩ = {T.std() / mean:.5f} ± 0.0004; canonical\nprediction √(2/N) = {np.sqrt(2 / ndof):.5f}.",
         "SESSION 08 · EX. 1", draw, "card_canonical.png")


# --- 12. Water turns the equilibrium around (Session 07, Ex. 4) -------------
def card_gauche_water():
    rows = [l.split() for l in (ROOT / "sessions/07-solvent-effects/ex4-dichloroethane-in-water/thermo.txt")
            .read_text().splitlines()[1:]]
    G = {(r[0], r[1]): float(r[5]) for r in rows}
    R, T = 1.987204e-3, 298.15
    pops = {}
    for medium in ("gas", "water"):
        dG = (G[("gauche", medium)] - G[("trans", medium)]) * HARTREE_TO_KCAL
        K = 2 * np.exp(-dG / (R * T))              # two mirror-image gauche conformers
        pops[medium] = 100 * K / (1 + K)

    def draw(ax):
        x = np.arange(2)
        ax.bar(x, [100] * 2, width=0.6, color=SURFACE, edgecolor=INK_2, lw=0.8, zorder=1)
        ax.bar(x, list(pops.values()), width=0.6, color=[BLUE, AQUA], zorder=2)
        for xi, p in zip(x, pops.values()):
            ax.text(xi, p + 3, f"{p:.0f} %", ha="center", fontsize=8.5, color=INK)
        ax.axhline(50, color=INK_2, lw=0.8, ls=(0, (4, 3)), zorder=3)
        ax.text(0.5, 52, "half", fontsize=7, color=INK_2, ha="center")
        ax.set_xticks(x, ["gas phase", "water (SMD)"], fontsize=8)
        ax.set_ylim(0, 100)
        ax.set_ylabel("gauche at 298 K (%)", fontsize=8)
        ax.grid(axis="x", visible=False)

    card(f"{pops['water']:.0f}", "% gauche", "Water turns the\nequilibrium around",
         f"1,2-dichloroethane, HF/6-31G*: {pops['gas']:.0f} % gauche in\nthe gas phase, the majority in water. ΔG\nmoves by 1.6 kcal/mol; K is exponential.",
         "SESSION 07 · EX. 4", draw, "card_gauche_water.png")


# --- 13. One correlation, set by six residues (Session 08 report) ------------
def card_bfactors():
    src = S08 / "report/source"
    res = np.loadtxt(src / "ubq_rmsf_ca.dat", usecols=0).astype(int)
    rmsf = np.loadtxt(src / "ubq_rmsf_ca.dat", usecols=3)
    B_x = np.loadtxt(src / "1ubq_bfac_ca.dat", usecols=1)
    B_md = 8 * np.pi ** 2 / 3 * rmsf ** 2          # RMSF -> isotropic B
    core = res <= 70                               # residues 71-76: the C-terminal tail
    r_all = np.corrcoef(B_x, B_md)[0, 1]
    r_core = np.corrcoef(B_x[core], B_md[core])[0, 1]

    def draw(ax):
        lims = [1.5, 70]
        ax.plot(lims, lims, color=INK_2, lw=0.8, ls=(0, (4, 3)))
        ax.scatter(B_x[core], B_md[core], s=12, color=BLUE, lw=0, zorder=2)
        ax.scatter(B_x[~core], B_md[~core], s=22, facecolor="white", edgecolor=ORANGE, lw=1.2, zorder=3)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlim(lims)
        ax.set_ylim(lims)
        for axis in (ax.xaxis, ax.yaxis):
            axis.set_major_locator(plt.FixedLocator([2, 5, 10, 20, 50]))
            axis.set_major_formatter(plt.ScalarFormatter())
            axis.set_minor_formatter(plt.NullFormatter())
        ax.text(1.8, 50, f"all 76: r = {r_all:.2f}", fontsize=7.5, color=INK_2)
        ax.text(1.8, 34, f"tail removed: r = {r_core:.2f}", fontsize=7.5, color=BLUE)
        ax.text(19, 8.5, "tail", fontsize=7.5, color=ORANGE)
        ax.set_xlabel(r"$B$, crystal 1UBQ (Å$^2$)", fontsize=8)
        ax.set_ylabel(r"$B$, 100 ps of MD (Å$^2$)", fontsize=8)

    card(f"{r_all:.2f}", "r", "One correlation,\nset by six residues",
         f"Ubiquitin flexibility, MD against crystal.\nWithout the six residues of the tail,\nr falls from {r_all:.2f} to {r_core:.2f}.",
         "SESSION 08 · REPORT", draw, "card_bfactors.png")


# --- 14 and 15. The final exercise: half-life and regioselectivity ----------
S09 = ROOT / "sessions/09-final-exercise"


def final_results():
    """Rows gas, benzene, ethanol, methanol of results.dat."""
    r = np.loadtxt(S09 / "results.dat")
    return dict(zip(["gas", "benzene", "ethanol", "methanol"], r))


def card_halflife():
    r = final_results()
    days = {"gas": r["gas"][5], "benzene": r["benzene"][5], "EtOH": r["ethanol"][5], "MeOH": r["methanol"][5]}
    exp_days = 3.0                                    # 53 % after 72 h, about one half-life
    years_bz = days["benzene"] / 365.25
    ratio = days["benzene"] / exp_days

    def draw(ax):
        labels = list(days) + ["flask"]
        values = list(days.values()) + [exp_days]
        colours = [INK_2, BLUE, AQUA, AQUA, ORANGE]
        ax.barh(range(5), values, color=colours, height=0.6)
        ax.set_xscale("log")
        ax.set_yticks(range(5), labels, fontsize=8)
        ax.invert_yaxis()
        ticks = [1, 7, 30, 365.25, 3652.5, 36525]
        ax.xaxis.set_major_locator(plt.FixedLocator(ticks))
        ax.xaxis.set_minor_locator(plt.NullLocator())
        ax.set_xticks(ticks, ["1 d", "1 wk", "1 mo", "1 yr", "10 yr", "100 yr"], fontsize=7)
        ax.set_xlim(0.5, 1e5)
        ax.set_xlabel("half-life of 2-nitrofuran, 423 K", fontsize=8)
        ax.grid(axis="y", visible=False)

    card(f"{years_bz:.0f}", "years", "B3LYP's half-life;\nthe flask needs 3 days",
         f"2-nitrofuran + isoprene in benzene, 150 °C.\nAbout {round(ratio, -3):,.0f} times too slow: the barrier is about\n33 kJ/mol too high, and dispersion is missing.",
         "FINAL EXERCISE", draw, "card_halflife.png")


def card_regio():
    r = final_results()
    ratio = {"gas": r["gas"][7], "benzene": r["benzene"][7], "MeOH": r["methanol"][7]}
    err = R_KJ * 423.15 * np.log(ratio["benzene"])

    def draw(ax):
        labels = list(ratio) + ["experiment"]
        values = list(ratio.values()) + [1.0]
        ax.bar(range(4), values, color=[INK_2, BLUE, AQUA, ORANGE], width=0.6)
        ax.set_yscale("log")
        ax.set_xticks(range(4), labels, fontsize=8)
        for x, v in enumerate(values):
            ax.text(x, v * 1.25, f"{v:.1f}" if v < 10 else f"{v:.0f}", ha="center", fontsize=8, color=INK)
        ax.set_ylim(0.5, 150)
        ax.yaxis.set_major_locator(plt.FixedLocator([1, 3, 10, 30, 100]))
        ax.yaxis.set_major_formatter(plt.ScalarFormatter())
        ax.yaxis.set_minor_formatter(plt.NullFormatter())
        ax.set_ylabel("regioisomer I : II", fontsize=8)
        ax.grid(axis="x", visible=False)

    card(f"{err:.1f}", "kJ/mol", "Wrong by 33 in the barrier,\nby 4 in the selectivity",
         f"B3LYP predicts I : II = {ratio['benzene']:.1f} in benzene; the flask\ngives 1 : 1. Differences hold up far better\nthan absolute values. Methanol: {ratio['MeOH']:.0f} : 1.",
         "FINAL EXERCISE", draw, "card_regio.png")


if __name__ == "__main__":
    card_rhf()
    card_gauche()
    card_agreement()
    card_anomeric()
    card_saddle()
    card_double_well()
    card_water()
    card_cis()
    card_axis()
    card_canonical()
    card_gauche_water()
    card_bfactors()
    card_halflife()
    card_regio()

"""Energies, barriers, rate constants and selectivities of the final exercise.

Usage (from this folder):
    python analyze.py --extract   # read the Gaussian logs, write energies.dat (needs the .log files)
    python analyze.py             # from energies.dat alone: print and write results.dat

The logs are not tracked; energies.dat is. Everything below the extraction
uses only energies.dat, so the numbers can be checked from the repository.

Conventions, as in the presentation: 423.15 K (150 C, the experiment);
standard state 1 mol m-3 for the bimolecular step (from Gaussian's 1 bar,
c = p/RT = 28.43 mol m-3 at 423 K); k = 2 (k1 + k2) for one regioisomer
(two endo transition states, each on two faces of the furan).
In solution, Delta H and Delta S at 298.15 K are held constant up to 423 K.
"""
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
HARTREE_KJ = 2625.4996
R = 8.314462618e-3                      # kJ mol-1 K-1
KB_H = 1.380649e-23 / 6.62607015e-34    # s-1 K-1
T = 423.15
C_1BAR = 1e5 / (8.314462618 * T)        # mol m-3 of an ideal gas at 1 bar and T
ISO = 6.7e3                             # mol m-3 of isoprene, 12 equiv in benzene (Della Rosa 2005)
SPECIES = ["nf", "iso-trans", "prod", "prod-II", "ts1", "ts2", "ts3", "ts4"]
PHASES = {"gas": "gas/{}_gas.log", "ethanol": "ethanol/{}_ethanol.log", "methanol": "methanol/{}_methanol.log"}


def last(pattern, text, group=1):
    m = re.findall(pattern, text)
    return float(m[-1]) if m else np.nan


def extract():
    rows = []
    for phase, tmpl in PHASES.items():
        for sp in SPECIES:
            log = HERE / tmpl.format(sp)
            if not log.exists():
                continue
            t = log.read_text(errors="ignore")
            e = last(r"SCF Done:\s+E\(\S+\)\s+=\s+(-?\d+\.\d+)", t)
            h = last(r"Sum of electronic and thermal Enthalpies=\s+(-?\d+\.\d+)", t)
            g = last(r"Sum of electronic and thermal Free Energies=\s+(-?\d+\.\d+)", t)
            nu = re.findall(r"Frequencies --\s+(-?\d+\.\d+)", t)
            mu = last(r"Tot=\s+(\d+\.\d+)", t)
            gc423 = np.nan
            fc = HERE / f"{phase}/fc423_{sp}.txt"
            if fc.exists():
                gc423 = last(r"Thermal correction to Gibbs Free Energy=\s+(-?\d+\.\d+)", fc.read_text(errors="ignore"))
            rows.append((phase, sp, e, h, g, gc423, float(nu[0]) if nu else np.nan, mu))
    # benzene: SMD single points on the gas geometries
    for sp in SPECIES:
        log = HERE / f"benzene/{sp}_b3lyp_bz.log"
        if log.exists():
            e = last(r"SCF Done:\s+E\(\S+\)\s+=\s+(-?\d+\.\d+)", log.read_text(errors="ignore"))
            rows.append(("benzene", sp, e, np.nan, np.nan, np.nan, np.nan, np.nan))
    with open(HERE / "energies.dat", "w") as f:
        f.write("# phase species E_h H298_h G298_h Gcorr423_h nu1_cm-1 mu_D   (hartree; 1 atm at 298 K, 1 bar at 423 K)\n")
        for r in rows:
            f.write(" ".join(str(x) if isinstance(x, str) else ("nan" if np.isnan(x) else f"{x:.6f}") for x in r) + "\n")
    print(f"Written energies.dat, {len(rows)} rows")


def load():
    d = {}
    for line in (HERE / "energies.dat").read_text().splitlines():
        if line.startswith("#"):
            continue
        p, s, *v = line.split()
        d[(p, s)] = dict(zip(["E", "H", "G", "gc423", "nu1", "mu"], map(float, v)))
    return d


def barrier(d, phase, ts):
    """Delta G at 423 K, 1 mol m-3, from nf + s-trans isoprene, kJ/mol; and Delta H (298 K)."""
    a, b, c = (d[(phase, x)] for x in (ts, "nf", "iso-trans"))
    corr = R * T * np.log(C_1BAR)
    if phase == "gas":
        g = lambda x: x["E"] + x["gc423"]
        dG = (g(a) - g(b) - g(c)) * HARTREE_KJ
    elif phase == "benzene":
        # solvated energy + gas-phase thermal correction at 423 K
        gas = {x: d[("gas", x)] for x in (ts, "nf", "iso-trans")}
        g = lambda x, s: x["E"] + gas[s]["gc423"]
        dG = (g(a, ts) - g(b, "nf") - g(c, "iso-trans")) * HARTREE_KJ
    else:
        dH = (a["H"] - b["H"] - c["H"]) * HARTREE_KJ
        dG298 = (a["G"] - b["G"] - c["G"]) * HARTREE_KJ
        dS = (dH - dG298) / 298.15
        dG = dH - T * dS
    return dG + corr


def eyring(dG):
    return KB_H * T * np.exp(-dG / (R * T))   # m3 mol-1 s-1 with c = 1 mol m-3


def main():
    d = load()
    out = []
    for phase in ("gas", "benzene", "ethanol", "methanol"):
        g = {ts: barrier(d, phase, ts) for ts in ("ts1", "ts2", "ts3", "ts4") if (phase, ts) in d}
        k = {ts: eyring(v) for ts, v in g.items()}
        kI = 2 * (k["ts1"] + k["ts2"])
        t12 = np.log(2) / (kI * ISO)
        endo = k["ts1"] / (k["ts1"] + k["ts2"])
        regio = (k["ts1"] + k["ts2"]) / (k.get("ts3", np.nan) + k.get("ts4", np.nan))
        print(f"{phase:9s} dG(ts1..ts4) = " + " ".join(f"{v:6.1f}" for v in g.values())
              + f" kJ/mol | k = {kI:.2g} m3/mol/s | t1/2 = {t12 / 86400:.3g} d | endo-NO2 {100 * endo:.0f} % | I:II = {regio:.2f}")
        out.append((phase, *[g.get(t, np.nan) for t in ("ts1", "ts2", "ts3", "ts4")], kI, t12 / 86400, endo, regio))
    np.savetxt(HERE / "results.dat", np.array([o[1:] for o in out]), fmt="%.4g",
               header="rows: gas benzene ethanol methanol | dG_ts1 dG_ts2 dG_ts3 dG_ts4 (kJ/mol, 423 K, 1 mol m-3) "
                      "k_regioI (m3/mol/s) t_half (days) endo_NO2_fraction regio_I_over_II")
    print("Written results.dat")


if __name__ == "__main__":
    extract() if "--extract" in sys.argv else main()

# Computational Chemistry

Coursework portfolio for a university course in computational chemistry. Each session is a short, self-contained study: the chemical questions, the calculations used to answer them, the scripts that automate them, and what the results say, with a written report when the session has one.

The aim is to show the whole workflow, not only the final numbers: how each calculation is set up, how the output is processed, and how the results are read against theory and experiment.

## Featured findings

<table>
<tr>
<td width="50%"><a href="sessions/02-hartree-fock/"><img src="docs/cards/card_rhf.png" alt="7.6 eV: restricted Hartree-Fock cannot break a bond"></a></td>
<td width="50%"><a href="sessions/03-geometries-and-conformers/report/"><img src="docs/cards/card_gauche.png" alt="8 %: gauche 1,2-dichloroethane, a third of the real amount"></a></td>
</tr>
</table>
<table>
<tr>
<td width="50%"><a href="sessions/03-geometries-and-conformers/ex7-fluoromethanol-rotation/"><img src="docs/cards/card_anomeric.png" alt="5.2 kcal/mol: anti is the worst conformer of fluoromethanol"></a></td>
<td width="50%"><a href="sessions/03-geometries-and-conformers/ex8-glycine-conformers/#planar-b-and-d-are-saddle-points"><img src="docs/cards/card_saddle.png" alt="3.4 kcal/mol: imposed symmetry hid a saddle point"></a></td>
</tr>
</table>
<table>
<tr>
<td width="50%"><a href="sessions/03-geometries-and-conformers/ex1-optimized-geometries/#cross-checks-with-session-02"><img src="docs/cards/card_agreement.png" alt="0.001 Angstrom: two methods, two sessions, one bond length"></a></td>
<td width="50%"><a href="sessions/04-sn2-reaction/ex4-transition-state/#the-double-well-profile"><img src="docs/cards/card_double_well.png" alt="-11.5 kcal/mol: a transition state below the reactants"></a></td>
</tr>
</table>
<table>
<tr>
<td width="50%"><a href="sessions/04-sn2-reaction/report/"><img src="docs/cards/card_water.png" alt="+20.9 kcal/mol: water turns the double well into a barrier"></a></td>
<td width="50%"><a href="sessions/05-06-excited-states/ex6-uv-vis-aldehydes/"><img src="docs/cards/card_cis.png" alt="38 nm: CIS converges, to the wrong answer"></a></td>
</tr>
</table>
<table>
<tr>
<td width="50%"><a href="sessions/07-solvent-effects/report/"><img src="docs/cards/card_axis.png" alt="R2 0.98: same points, a different axis"></a></td>
<td width="50%"><a href="sessions/08-molecular-dynamics/ex1-water/#energy-and-temperature"><img src="docs/cards/card_canonical.png" alt="9999 degrees of freedom: temperature noise, predicted by N alone"></a></td>
</tr>
</table>
<table>
<tr>
<td width="50%"><a href="sessions/07-solvent-effects/ex4-dichloroethane-in-water/"><img src="docs/cards/card_gauche_water.png" alt="58 % gauche: water turns the equilibrium around"></a></td>
<td width="50%"><a href="sessions/08-molecular-dynamics/report/"><img src="docs/cards/card_bfactors.png" alt="r 0.82: one correlation, set by six residues"></a></td>
</tr>
</table>
<table>
<tr>
<td width="50%"><a href="sessions/09-final-exercise/"><img src="docs/cards/card_halflife.png" alt="110 years: B3LYP's half-life; the flask needs 3 days"></a></td>
<td width="50%"><a href="sessions/09-final-exercise/#beyond-the-presentation-the-regioselectivity"><img src="docs/cards/card_regio.png" alt="4.4 kJ/mol: wrong by 33 in the barrier, by 4 in the selectivity"></a></td>
</tr>
</table>

Each card links to the full story. They are drawn from the session data by [`docs/make_cards.py`](docs/make_cards.py).

## Bash for Gaussian: a field guide

Most of the work in this course happens around Gaussian, not inside it: writing dozens of nearly identical inputs, launching them, checking that they finished, and digging a few numbers out of outputs thousands of lines long. **[The guide](docs/bash-for-gaussian.md)** collects the Bash that does it, built from the scripts in this repository and from the mistakes made while writing them.

- **Run**: [Launch every job in a folder safely](docs/bash-for-gaussian.md#1-running-every-job-in-a-folder-safely), skipping the ones that already finished
- **Generate**: [Build dozens of inputs from one template](docs/bash-for-gaussian.md#5-generating-inputs-from-a-template) with `sed`, and [map file names to settings](docs/bash-for-gaussian.md#8-mapping-names-with-case) with `case`
- **Extract**: [Pull one number out of a log](docs/bash-for-gaussian.md#2-pulling-one-number-out-of-a-log), [read a table of any length with awk](docs/bash-for-gaussian.md#3-reading-a-table-of-any-length-with-awk), and [do the arithmetic](docs/bash-for-gaussian.md#4-doing-arithmetic-with-shell-values) on the way
- **Debug**: [Bugs that seemed to work](docs/bash-for-gaussian.md#10-bugs-worth-remembering), [what to do when a whole batch fails](docs/bash-for-gaussian.md#11-when-a-batch-fails), and how to get a stuck terminal back

Every pattern is shown on the real Gaussian output it reads, and ends with links to the exact lines of every script that uses it.

## Sessions

| # | Topic | Methods | Highlights |
|---|-------|---------|------------|
| 01 | [**Linux and Z-matrices**](sessions/01-linux-and-z-matrices/) | HF/3-21G · Gaussian 09 | Describing a molecule the way Gaussian reads it: shared variables that build in symmetry, cis and trans from a single dihedral, and the dummy atoms a linear molecule cannot do without. First single points of water and methanol |
| 02 | [**Hartree–Fock in practice**](sessions/02-hartree-fock/) | HF, RHF/UHF · STO-3G → 6-31G(d,p) · Gaussian 09 | How far the basis set moves energies and bond lengths. Why restricted HF cannot break H₂, ending 7.6 eV above two H atoms, and how UHF fixes it at the price of spin contamination. [Full report](sessions/02-hartree-fock/report/report.pdf) |
| 03 | [**Geometries, frequencies and conformers**](sessions/03-geometries-and-conformers/) | HF, B3LYP · STO-3G → 6-311G* · Gaussian 09 | Optimised geometries against experiment, matching the Session 02 scans to 0.001 Å. Normal modes read from the displacement vectors. What B3LYP fixes over HF. Then three conformational problems: the gauche population of 1,2-dichloroethane ([case study and report](sessions/03-geometries-and-conformers/report/)), the anomeric effect in fluoromethanol, and glycine, where imposed symmetry hid two saddle points |
| 04 | [**An SN2 reaction**](sessions/04-sn2-reaction/) | HF/6-31+G* · Gaussian 09 | F⁻ + CH₃Cl → CH₃F + Cl⁻, one stationary point at a time. Diffuse functions for the anions, frequencies even for single atoms, and ion-dipole complexes where the bond is already 28 % softer in frequency before the reaction starts. A potential energy surface of 99 points, and its pass optimised into the transition state of a double well, 11.5 kcal/mol below the reactants. Then the same reaction in water, where the double well becomes a barrier of 20.9 kcal/mol ([case study and report](sessions/04-sn2-reaction/report/)). A first transition state on HCN → CNH. The IRC comes next *(in progress)* |
| 05–06 | [**Excited states**](sessions/05-06-excited-states/) | CIS, ZINDO, TD-B3LYP · 3-21G → 6-311++G** · Gaussian 09 | Semiempirical and post-HF methods meet UV–Vis spectra. CIS converges with the basis set to bands 40 nm short of experiment, because what it lacks is correlation; TD-B3LYP cuts the error to 7–15 nm and ZINDO, fitted to spectra, does best on the two shorter molecules ([case study and report](sessions/05-06-excited-states/report/)) |
| 07 | [**Solvent effects**](sessions/07-solvent-effects/) | HF · PCM, SMD · Gaussian 09 | The gas phase is left behind. In water, 1,2-dichloroethane turns from 8 % to 58 % gauche, and the SN2 barrier from the complex rises from 3 to 17 kcal/mol. The Menshutkin reaction in six media shows that solvent effects saturate against ε because the reaction field does, through the Onsager function f(ε): against f(ε) every quantity is a straight line ([case study and report](sessions/07-solvent-effects/report/)). Along the way, a symmetry number that Gaussian can miss and the 0.65 kcal/mol it costs *(in progress)* |
| 08 | [**Molecular dynamics**](sessions/08-molecular-dynamics/) | Classical MD · AMBER, CHARMM · NAMD, VMD | From one structure to an ensemble: water, a sodium ion and the protein ubiquitin, 100 ps each. The temperature of water fluctuates exactly as the canonical ensemble predicts from its 9999 degrees of freedom, and its energy fluctuation gives a heat capacity 50 % too high, because a water meant to be rigid runs as three classical springs. TIP3P gets the hydrogen bond but not the tetrahedral second shell; Na⁺ holds 5.8 waters at 2.38 Å, as X-ray diffraction finds. Ubiquitin against its crystal: 100 ps find where the protein is flexible only in part, and a correlation of 0.82 over the chain is set by six residues ([case study and report](sessions/08-molecular-dynamics/report/)) |
| 09 | [**Final exercise: a slow Diels–Alder**](sessions/09-final-exercise/) | B3LYP/6-31+G(d) · SMD · TST · Gaussian 09 | 2-nitrofuran + isoprene, defended as a presentation. Four transition states and one step in the gas phase; in methanol, an asynchronous transition state that leads to a cyclic nitronate, and a barrier 30 kJ/mol lower. Against the experiment, B3LYP is 33 kJ/mol too slow, and dispersion is what it misses; its regioselectivity, 3.5 : 1 against 1 : 1, errs by only 4 kJ/mol ([presentation](sessions/09-final-exercise/presentation/presentation.pdf)) |

The final exercise closes the course and this repository.

## Repository layout

```
.
├── README.md                      # This page
├── LICENSE                        # MIT, for the code
├── LICENSE-CC-BY-4.0              # CC BY 4.0, for text, figures and data
├── docs/
│   ├── bash-for-gaussian.md       # Bash patterns used in every session, linked to the exact script lines
│   ├── make_cards.py              # Builds the featured-findings cards from the session data
│   ├── make_banner.py             # Builds banner.png, water through Sessions 01 to 03 (shown in Session 01)
│   └── cards/
└── sessions/
    ├── 01-linux-and-z-matrices/   # Z-matrices and first calculations (no report)
    ├── 02-hartree-fock/
    │   ├── README.md              # Session overview: figures, key results, conclusions
    │   ├── report/
    │   │   ├── report.pdf         # Written report (Ex. 6)
    │   │   └── preview.png        # Thumbnail shown in the README
    │   ├── figures/               # PNG figures, built by plot_figures.py
    │   ├── plot_figures.py        # Rebuilds every figure from the data files
    │   ├── run.sh                 # Runs all Gaussian inputs in a folder, skipping finished jobs
    │   ├── ex2-basis-sets/        # One folder per exercise:
    │   ├── ex3-bond-scans/        #   README.md    task, approach, results
    │   ├── ex4-rhf-dissociation/  #   *.com        Gaussian inputs
    │   ├── ex5-uhf-initial-guess/ #   *.sh         Bash scripts, commented line by line
    │   └── ex6-rhf-vs-uhf/        #   *.txt, *.dat extracted data
    ├── 03-geometries-and-conformers/ # Same layout
    │   ├── README.md
    │   ├── report/                # Report (Ex. 5 + 6) and the case study behind it
    │   ├── figures/
    │   ├── plot_figures.py
    │   ├── run.sh
    │   ├── ex1-optimized-geometries/
    │   ├── ex2-vibrational-frequencies/
    │   ├── ex3-ammonia-frequencies/
    │   ├── ex4-hf-vs-b3lyp/
    │   ├── ex5-dichloroethane-scan/
    │   ├── ex6-conformer-thermochemistry/
    │   ├── ex7-fluoromethanol-rotation/
    │   └── ex8-glycine-conformers/
    ├── 04-sn2-reaction/           # Same layout (in progress)
    ├── 05-06-excited-states/      # Sessions 05 and 06, taught together
    ├── 07-solvent-effects/        # Same layout (in progress)
    ├── 08-molecular-dynamics/     # NAMD and VMD; analysis scripts in Python
    └── 09-final-exercise/         # Diels–Alder of 2-nitrofuran and isoprene, and the presentation
```

Every session follows the same layout. A `report/` folder appears only when the session has a written report.

**Where to start:** a session README ([02](sessions/02-hartree-fock/), [03](sessions/03-geometries-and-conformers/)) for the results, an exercise README for the reasoning behind each step, and the [Bash guide](docs/bash-for-gaussian.md) for how the scripts work.

**What is tracked:** inputs, scripts, extracted data, figures, reports and their READMEs. Raw Gaussian outputs (`.log`, `.chk`) are left out — with the sole exception of the four `.log` files in [`sessions/07-solvent-effects/ex8-menshutkin/logs/`](sessions/07-solvent-effects/ex8-menshutkin/logs/), kept to audit the report numbers directly — since everything else the analysis needs is in the extracted data, and every figure can be rebuilt from the repository alone. The molecular dynamics trajectories and logs of Session 08 are left out for the same reason, and for their size. [`.gitattributes`](.gitattributes) keeps Unix line endings on scripts and inputs, so they run on Linux even after passing through Windows.

## Tools

- **Electronic structure:** Gaussian 09
- **Molecular dynamics:** NAMD (simulation), VMD (visualisation and analysis)
- **Automation:** Bash on Linux: job launching, input generation with `sed`, output parsing with `grep`/`awk`. See the **[Bash for Gaussian guide](docs/bash-for-gaussian.md)**
- **Analysis and figures:** Python 3 (`pip install -r requirements.txt` — NumPy, Matplotlib, SciPy); PGFPlots/TikZ in the reports
- **Reports:** LaTeX

## Author

Martín Llorens Giménez

## License

© 2026 Martín Llorens Giménez.

- **Code** (`*.sh`, `*.py`, and the Gaussian inputs `*.com` and `*.zmat`): [MIT](LICENSE).
- **Everything else** (READMEs, figures, reports and their LaTeX sources, and the data files `*.txt` and `*.dat`): [CC BY 4.0](LICENSE-CC-BY-4.0). You may reuse and adapt it, including commercially, as long as you credit the author and link to this repository.

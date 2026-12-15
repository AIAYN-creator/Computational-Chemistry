# Final exercise — a slow Diels–Alder, explained

The exercise that closes the course: the Diels–Alder reaction between 2-nitrofuran and isoprene, studied with B3LYP/6-31+G(d), the SMD solvent model and transition-state theory, and defended in a 7-minute presentation on 1 December 2026.

<table>
<tr>
<td width="260"><a href="presentation/presentation.pdf"><img src="presentation/preview.png" width="240" alt="First slide of the presentation"></a></td>
<td>

### Presentation: *Breaking aromaticity has a price: a slow Diels–Alder, explained*

To act as a dienophile, the furan has to give up its aromaticity, and the reaction needs 72 h at 150 °C. The calculations find four transition states, a barrier of 216 kJ/mol in the gas phase that a polar solvent lowers by 30, and, in methanol, a path through a cyclic nitronate. Against the experiment, B3LYP is 33 kJ/mol too slow, and dispersion is what it misses.

**[Slides (PDF, 16 + 15 backup)](presentation/presentation.pdf)**

</td>
</tr>
</table>

## The question

Della Rosa, Kneeteman and Mancini (2005) heated 2-nitrofuran with 12 equivalents of isoprene in dry benzene, 150 °C for 72 h, and isolated 53 % of products from both regioisomers, 1 : 1, always after loss of HNO₂. The exercise (25-I) asks for four things, and the presentation added six more:

| | Objective | Media |
|---|---|---|
| O1 | Optimise the stationary points | gas, ethanol |
| O2 | ΔH and ΔG between them | gas, methanol |
| O3 | ν(NO₂) in reactant, transition state and product | gas, methanol |
| O4 | Rate constant from transition-state theory | gas, methanol |
| B1–B6 | 2D surface and IRC; benzene; a nitronate in methanol; regioisomer II and endo selectivity; half-life against the experiment; other functionals | |

## Results

### Four transition states, one step in the gas phase

Each regioisomer has two endo approaches, endo-NO₂ and endo-ring, and each of the four transition states has one imaginary frequency (507–522i cm⁻¹) whose mode forms both C–C bonds in phase. They were found by freezing the two forming bonds, optimising, and releasing with `opt=ts`; the IRC of ts1 and ts2 goes from the reactants to the Diels–Alder adduct with no intermediate.

![Gas-phase surface and minimum-energy path](presentation/slide6.png)

### In methanol, a nitronate

A polar solvent pulls the transition state off the diagonal: the two new bonds are 2.19 / 2.22 Å in the gas phase, 2.01 / 2.53 Å in benzene, and 1.95 / 3.21 Å in methanol, where one bond is formed and the other is not. Downhill from it, the IRC in methanol does not reach the Diels–Alder adduct but a cyclic nitronate, the product of a hetero-Diels–Alder in which a nitro oxygen bonds to the diene; a [3,3] shift, not computed, would lead to the same adduct. The nitro group of the methanol TS is already half a nitronate: N–O stretches from 1.24 to 1.28 Å and ν<sub>as</sub>(NO₂) drops by 140 cm⁻¹.

![The nitronate in methanol](presentation/slide8.png)

### Barriers and rates

![Solvent effect on the barrier](presentation/slide10.png)

| ts1, 423 K, c° = 1 mol m⁻³ | Gas | Benzene | Ethanol | Methanol |
|---|---|---|---|---|
| ΔG‡ (kJ/mol) | 216.0 | 219.0 | 190.1 | 186.5 |
| k = 2(k₁ + k₂) (m³ mol⁻¹ s⁻¹) | 7.8 × 10⁻¹⁴ | 3.0 × 10⁻¹⁴ | 8.6 × 10⁻¹¹ | 2.0 × 10⁻¹⁰ |
| Half-life with 12 equiv isoprene | 42 years | 110 years | 14 days | 6 days |
| Endo-NO₂ share (ts1 against ts2) | 50 % | 54 % | 71 % | 82 % |

Recomputed by [`analyze.py`](analyze.py) from [`energies.dat`](energies.dat) into [`results.dat`](results.dat); the presentation gives the same numbers, with 7.7 × 10⁻¹⁴ and 43 years for the gas phase, a rounding of the constants worth 0.04 kJ/mol.

- **Entropy is 40 % of the gas-phase barrier:** ΔH‡ = 126, −TΔS‡ = 90 kJ/mol. Two molecules become one.
- **Exothermic, yet endergonic:** ΔH = −75 but ΔG° = +20 kJ/mol; the reaction goes forward because isoprene is in large excess.
- **A polar solvent lowers the barrier by 30 kJ/mol, all of it enthalpy:** the dipole of the TS grows from 5.3 to 12.2 D in methanol. Benzene, the solvent of the experiment, raises it slightly.

![Rate constants and half-lives](presentation/slide12.png)

### Against the experiment

In benzene, B3LYP gives a half-life of 110 years; the experiment reaches 53 % in 72 h. That is 13 000 times too slow, 33 kJ/mol too high. Single points with dispersion bracket the experiment (ωB97X-D 192, B3LYP-D3 176, experiment about 186 kJ/mol): B3LYP misses the attraction between the two molecules in the TS. The solvent effect, a difference between phases, does not move with the functional (+3.0 and +3.4 kJ/mol for benzene).

![Three functionals against the experiment](presentation/slide18.png)

## Beyond the presentation: the regioselectivity

The presentation computed regioisomer II (ts3, ts4) but did not turn it into a ratio. With the same recipe, [`analyze.py`](analyze.py) gives, for I : II = (k₁ + k₂)/(k₃ + k₄):

| | Gas | Benzene | Methanol | Experiment (benzene) |
|---|---|---|---|---|
| I : II | 2.7 | 3.5 | 46 | 1 : 1 |

- **In benzene B3LYP overestimates the regioselectivity**, 3.5 against 1. The methyl position is set in the cycloaddition and survives the loss of HNO₂, so the ratio of the isolated products is the ratio of the cycloadditions.
- **The error is small in energy:** RT ln 3.5 = 4.4 kJ/mol at 423 K. Against the 33 kJ/mol of the absolute barrier, it puts a number on the closing argument of the presentation: differences at the same level are far more reliable than absolute values.
- **A prediction:** in methanol the reaction should become regioselective, about 46 : 1 for regioisomer I. Two caveats: in methanol the IRC was followed only for ts1, so the ratio assumes that ts2–ts4 lead to their own adducts; and the benzene values of ts3 and ts4 are single points on gas-phase geometries.

## Open questions

From the backup slides, each with the calculation that would close it: the [3,3] step from the nitronate to the adduct; whether the TS in methanol is ambimodal, leading to both products; explicit hydrogen bonds to methanol (cluster-continuum); and the barrier with a dispersion-corrected functional, optimised rather than as single points. To these, the regioselectivity above: whether a dispersion-corrected functional also brings I : II towards 1 : 1.

## Files

The folders are as they came from the virtual machine. The Gaussian `.log` and `.chk` files are not tracked; [`energies.dat`](energies.dat) holds what the analysis needs, and the backup slides T1–T8 of the [presentation](presentation/presentation.pdf) say from which log each number of the talk comes.

| Folder or file | What it is |
|---|---|
| [`gas/`](gas/) | Reactants, both products, the four TS (frozen, then free) and their stability checks; thermal corrections at 298 and 423 K (`fc298_*`, `fc423_*`), the summary `G_1bar.txt`, and the scripts that built the TS guesses |
| [`benzene/`](benzene/), [`ethanol/`](ethanol/), [`methanol/`](methanol/) | The same species with SMD: single points in benzene (B3LYP and ωB97X-D, and ts1 optimised), optimisations in ethanol and methanol, the nitronate |
| [`irc/`](irc/) | IRC inputs of ts1 (gas, benzene, methanol) and ts2 (gas) |
| [`beyond/`](beyond/), [`d3bz/`](d3bz/) | The relaxed 2D scan around ts1, and the B3LYP-D3 and ωB97X-D single points, in gas and in benzene |
| [`scripts/`](scripts/) | Geometry tools for the TS guesses (stretch, rotate, reflect) |
| [`extrae_modo.sh`](extrae_modo.sh), [`nu_no2.py`](nu_no2.py), [`irc_ends.py`](irc_ends.py) | The imaginary modes, the assignment of ν(NO₂) from the normal-mode vectors, and the end points of the IRCs |
| [`datos_25nov.txt`](datos_25nov.txt), [`dipolos.txt`](dipolos.txt), [`ts_modos.txt`](ts_modos.txt) | Extracted energies, dipoles and transition modes |
| [`analyze.py`](analyze.py), [`energies.dat`](energies.dat), [`results.dat`](results.dat) | The recomputation for this repository, and the regioselectivity |
| [`presentation/`](presentation/) | The slides as defended, and the images on this page |

**References.** C. Della Rosa, M. N. Kneeteman, P. M. E. Mancini, *Tetrahedron Lett.* **2005**, 46, 8711–8714, [doi:10.1016/j.tetlet.2005.10.042](https://doi.org/10.1016/j.tetlet.2005.10.042). The full list, with the mechanism and methods papers, is on the last slides of the presentation.

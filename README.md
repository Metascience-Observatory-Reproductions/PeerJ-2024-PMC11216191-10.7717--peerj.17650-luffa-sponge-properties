# Reproducing data in "Enhancing small-scale acetification processes using adsorbed Acetobacter pasteurianus UMCC 2951 on κ-carrageenan-coated luffa sponge" with a random number generator

**Summary**

- Five columns of the supplementary spreadsheet behind Table 1 (the raw measurements of twelve luffa-sponge pieces) equal the output of seeded NumPy normal streams after a standardise-and-rescale step: Weight and True density (seed 0), Bulk density (seed 2), Porosity (seed 3) and Specific surface area (seed 4). Two more columns (True volume, Bulk volume) are quotients of those.
- `replay.py` reproduces 79 of the 84 cells of the sheet's data block exactly at the printed precision; five cells (three Porosity, two Specific surface area, all in rows 1, 2 and 6) differ from the recipe and are listed under "Not explained".
- The paper presents these values as measurements: "Values are the average ± standard deviation (SD) measured from twelve pieces of LS." It does not say they were simulated.
- The generated columns have exactly the mean and (population) SD that Table 1 prints; Table 1's porosity and surface-area summaries are those of the published cells, which include the five cells that differ.

## Paper

Sriphochanart W, Krusong W, Samuela N, Somboon P, Sirisomboon P, Onmankhong J, Pornpukdeewattana S, Charoenrat T. "Enhancing small-scale acetification processes using adsorbed Acetobacter pasteurianus UMCC 2951 on κ-carrageenan-coated luffa sponge". *PeerJ* 12:e17650 (2024). DOI: [10.7717/peerj.17650](https://doi.org/10.7717/peerj.17650). Europe PMC: [PMC11216191](https://europepmc.org/article/PMC/PMC11216191).

## Table or Dataset

Table 1, "Values of LS parameters important for its use as an adsorbent in semi-continuous acetification", lists Weight 1.68 ± 0.06 g, True density 0.82 ± 0.02 g/cm³, Bulk density (2.48 ± 0.05)×10⁻² g/cm³, Porosity 54.55 ± 3.44 % and Specific surface area 4.24 ± 0.17 m²/g. Its footnote (Table 1 Notes) says: "Values are the average ± standard deviation (SD) measured from twelve pieces of LS."

Methods (LS properties analysis): "Twelve random LS samples were characterized in terms of properties such as weight, volume, true density, bulk density, porosity, and specific surface area." The same section gives true density as weight divided by true volume, and says porosity and specific surface area "were measured using a Mercury Intrusion Porosimeter: AutoPore V (Micromeritics, Norcross, GA, USA)". Data Availability: "The raw data used for illustrating Fig. 2 and for constructing Tables 1 and 2, and statistical analysis, are available in the Supplementary Files". The word "random" in the Methods refers to choosing the twelve sponge pieces. No sentence mentions simulated, generated or illustrative values.

The values transcribed here are `Sheet1` of Supplemental Information 1 (`peerj-12-17650-s001.xlsx`, titled "Raw data for preparation of the information presented in Tale 1"): twelve rows ("Replication 1" to "Replication 12") and seven columns, in `PeerJ-2024-PMC11216191-10.7717--peerj.17650-luffa-sponge-properties.csv`.

## Finding

The sheet's columns are reproduced by this recipe (Python shown; `replay.py` is the runnable version):

```python
import numpy as np
def column(seed, mean, sd, decimals=4):
    z = np.random.RandomState(seed).standard_normal(12)
    z = (z - z.mean()) / z.std()          # population SD (ddof=0)
    return np.round(mean + sd * z, decimals)

weight   = column(0, 1.68, 0.06)
density  = column(0, 0.82, 0.02)          # same stream as Weight
bulk_den = column(2, 0.0248, 0.0005)
porosity = column(3, 54.6, 3.4)           # 9 of 12 cells
sa       = column(4, 4.24, 0.17)          # 10 of 12 cells
true_vol = np.round(weight / density, 2)  # derived, from the rounded columns
bulk_vol = np.round(weight / bulk_den, 2) # derived, from the rounded columns
```

- **Ranges and distributions.** Each column is twelve standard-normal draws, rescaled so the twelve generated values have exactly the stated mean and population SD (before rounding to four decimals). The means and SDs (1.68 and 0.06, 0.82 and 0.02, 0.0248 and 0.0005, 4.24 and 0.17) are the rounded values printed in Table 1; for Porosity the recipe uses 54.6 and 3.4 (see "Not explained").
- **Stream positions.** All columns use the first twelve draws of their seed. Weight and True density use the same seed-0 draws, so they are exact linear functions of each other (r = 0.9999993 over the published rows, `checks.py` 3).
- **Derived columns.** True volume = round(Weight / True density, 2) and Bulk volume = round(Weight / Bulk density, 2), both from the *rounded* columns (12 of 12 rows each). The reverse (density from volume) fails in 10 of 12 rows, whereas the Methods define true density as weight divided by true volume.
- The paper does not say that any value was simulated or randomly generated.
- The original screen reported Weight (12 values), True density (12) and Specific surface area (10, rows 3 to 12). A re-screen of the transcribed sheet (`screen/out/`) also found a six-value Porosity block (rows 7 to 12); Bulk density, the rest of Porosity and the two volume columns were found here.


## Published vs generated values

Published (pub.) and generated (gen., rounded as printed) values, from `compare.csv`. Bold cells are the five that do not reproduce.

<table>
<tr><th rowspan="2">LS number</th><th colspan="2">Weight (g)</th><th colspan="2">True volume (cm<sup>3</sup>)</th><th colspan="2">Bulk volume (cm<sup>3</sup>)</th><th colspan="2">True density (g/cm<sup>3</sup>)</th><th colspan="2">Bulk density (g/cm<sup>3</sup>)</th><th colspan="2">Porosity (%)</th><th colspan="2">Specific surface area (m<sup>2</sup>/g)</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>Rep 1</td><td>1.7461</td><td>1.7461</td><td>2.07</td><td>2.07</td><td>70.41</td><td>70.41</td><td>0.842</td><td>0.8420</td><td>0.0248</td><td>0.0248</td><td><b>61.2605</b></td><td><b>61.8555</b></td><td><b>4.2903</b></td><td><b>4.2913</b></td></tr>
<tr><td>Rep 2</td><td>1.6574</td><td>1.6574</td><td>2.04</td><td>2.04</td><td>66.56</td><td>66.56</td><td>0.8125</td><td>0.8125</td><td>0.0249</td><td>0.0249</td><td><b>56.8125</b></td><td><b>56.8025</b></td><td><b>4.354</b></td><td><b>4.3940</b></td></tr>
<tr><td>Rep 3</td><td>1.695</td><td>1.6950</td><td>2.05</td><td>2.05</td><td>70.33</td><td>70.33</td><td>0.825</td><td>0.8250</td><td>0.0241</td><td>0.0241</td><td>55.5318</td><td>55.5318</td><td>4.0522</td><td>4.0522</td></tr>
<tr><td>Rep 4</td><td>1.7771</td><td>1.7771</td><td>2.08</td><td>2.08</td><td>69.42</td><td>69.42</td><td>0.8524</td><td>0.8524</td><td>0.0256</td><td>0.0256</td><td>48.207</td><td>48.2070</td><td>4.4382</td><td>4.4382</td></tr>
<tr><td>Rep 5</td><td>1.7528</td><td>1.7528</td><td>2.08</td><td>2.08</td><td>72.43</td><td>72.43</td><td>0.8443</td><td>0.8443</td><td>0.0242</td><td>0.0242</td><td>54.1345</td><td>54.1345</td><td>4.1842</td><td>4.1842</td></tr>
<tr><td>Rep 6</td><td>1.5678</td><td>1.5678</td><td>2</td><td>2.00</td><td>63.73</td><td>63.73</td><td>0.7826</td><td>0.7826</td><td>0.0246</td><td>0.0246</td><td><b>53.8654</b></td><td><b>53.8454</b></td><td>3.9177</td><td>3.9177</td></tr>
<tr><td>Rep 7</td><td>1.6931</td><td>1.6931</td><td>2.05</td><td>2.05</td><td>67.45</td><td>67.45</td><td>0.8244</td><td>0.8244</td><td>0.0251</td><td>0.0251</td><td>54.862</td><td>54.8620</td><td>4.1318</td><td>4.1318</td></tr>
<tr><td>Rep 8</td><td>1.6215</td><td>1.6215</td><td>2.03</td><td>2.03</td><td>66.45</td><td>66.45</td><td>0.8005</td><td>0.8005</td><td>0.0244</td><td>0.0244</td><td>52.828</td><td>52.8280</td><td>4.4165</td><td>4.4165</td></tr>
<tr><td>Rep 9</td><td>1.6246</td><td>1.6246</td><td>2.03</td><td>2.03</td><td>66.31</td><td>66.31</td><td>0.8015</td><td>0.8015</td><td>0.0245</td><td>0.0245</td><td>55.0074</td><td>55.0074</td><td>4.3557</td><td>4.3557</td></tr>
<tr><td>Rep 10</td><td>1.658</td><td>1.6580</td><td>2.04</td><td>2.04</td><td>67.4</td><td>67.40</td><td>0.8127</td><td>0.8127</td><td>0.0246</td><td>0.0246</td><td>53.3877</td><td>53.3877</td><td>4.0176</td><td>4.0176</td></tr>
<tr><td>Rep 11</td><td>1.6407</td><td>1.6407</td><td>2.03</td><td>2.03</td><td>65.37</td><td>65.37</td><td>0.8069</td><td>0.8069</td><td>0.0251</td><td>0.0251</td><td>50.2611</td><td>50.2611</td><td>4.4211</td><td>4.4211</td></tr>
<tr><td>Rep 12</td><td>1.7259</td><td>1.7259</td><td>2.07</td><td>2.07</td><td>66.9</td><td>66.90</td><td>0.8353</td><td>0.8353</td><td>0.0258</td><td>0.0258</td><td>58.4771</td><td>58.4771</td><td>4.2597</td><td>4.2597</td></tr>
</table>


## Supporting observations (`python checks.py`)

1. **Table 1 summaries.** The mean ± SD of the twelve published cells (sample SD, as the sheet's `STDEV`) rounds to every Table 1 entry: Weight 1.68000 ± 0.06268, True density 0.82001 ± 0.02090, Bulk density 0.02481 ± 0.00052, Porosity 54.55292 ± 3.44341, Specific surface area 4.23658 ± 0.17473.
2. **Generated summaries.** The unrounded generated columns have mean 1.68, 0.82, 0.0248, 54.6 and 4.24 and population SD 0.06, 0.02, 0.0005, 3.4 and 0.17 exactly; their sample SDs are 0.06267, 0.02089, 0.00052, 3.55118 and 0.17756.
3. **One stream for two columns.** Weight and True density: r = 0.9999993.
4. **Derived columns.** See Finding: 12 of 12 rows (True volume), 12 of 12 (Bulk volume); True density from True volume 2 of 12.
5. **The five cells that differ** (character comparison at four decimals): Specific surface area Rep 1 (4.2903 vs 4.2913, 1 character), Rep 2 (4.354 vs 4.3940, 1 character); Porosity Rep 2 (56.8125 vs 56.8025, 1), Rep 6 (53.8654 vs 53.8454, 1), Rep 1 (61.2605 vs 61.8555, 3).
6. **Effect on the Table 1 summaries.** Porosity: the published cells give 54.5529 ± 3.4434 (Table 1: 54.55 ± 3.44); the generated cells would give 54.6000 ± 3.5512. Specific surface area: 4.2366 ± 0.1747 published vs 4.2400 ± 0.1776 generated (Table 1: 4.24 ± 0.17).
7. **Printed decimals.** Values print with 3 or 4 decimals where trailing zeros were dropped; Bulk density always has 4.
8. **Seed scan.** Over seeds 0 to 199, the best seed per column is 0 (Weight, |r| = 1.0000; next best seed 113, 0.865), 0 (True density), 2 (Bulk density, 0.9986; next 0.794), 3 (Porosity, 0.9993; next 0.775) and 4 (Specific surface area, 0.9980; next 0.717). True volume and Bulk volume match no seed.
9. **Supplemental Information 2 (raw data for Table 2).** All 19 replicate triplets that Table 2 prints as mean ± SD have exactly that mean and sample SD. 15 of them have the form (m, m + d, m − d) or (m, m − d, m + d). This is not a generator pattern; it is listed because it shows how the raw data relate to Table 2.
10. **Supplemental Information 3 (raw data for Figure 2).** In all 86 rows, Replicate 3 of the acidity series equals the mean of Replicates 1 and 2 to within 0.0005 (exactly in 37). The ethanol series does not follow this (0 of 86).

Screening these other files with the detector (CPU, `screen/`): S2 (Table 2 raw data, 14 sequences) completed with no hits; the three S3 panels (Figure 2 raw data) stopped at the detector's 600 s limit with no hits found before it, so that result is incomplete.

## Not explained

- **Five cells.** Porosity Rep 1, Rep 2, Rep 6 and Specific surface area Rep 1, Rep 2 differ from the recipe's value (observation 5). Four differ in one digit, which could be a later edit or transcription slip; this has not been checked against any original record. The recipe's Porosity parameters (54.6, 3.4) are those that reproduce the nine other cells.
- **Bulk density and Porosity.** The original screen reported no Bulk density or Porosity block. Their seeds (2, 3) were found here by the seed scan (observation 8) and checked on every cell.
- **Why seeds 0 to 4.** Seeds 0, 2, 3 and 4 appear; seed 1 was not found in any column of the sheet.
- **Source of the numbers.** The Methods say porosity and surface area were measured by mercury intrusion porosimetry; this repository cannot say how the values in the sheet were produced.

## Open checks

- No earlier version (thesis, preprint, conference paper) by the authors was searched for; one could show how the Table 1 values were first reported.
- The instrument output (AutoPore V reports) is not available to compare with the sheet.
- The Figure 2 plots were not compared with the S3 values.
- The CPU screens of S3 (Figure 2) stopped at the detector's 600 s limit with no hits, so they are not exhaustive; a GPU screen of S3 has not been run.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Generator: `numpy_legacy:normal:even`, i.e. `np.random.RandomState(seed).standard_normal(12)`. The legacy generator makes normal draws in pairs (polar method), so twelve draws use six pairs and nothing is discarded; the stream starts at draw 0 in every column.
- The detector's fit for Weight is 1.63134 + 0.06504·z with z the raw draws; this is the standardise-and-rescale recipe written as an affine map (a = mean − sd·mean(z)/sd(z), b = sd/sd(z)).
- Rounding is `np.round` to four decimals for the scaled columns and to two for the volumes; `compare.csv` holds the unrounded generated values.
- The sheet's Average and SD rows are formulas (`AVERAGE`, `STDEV`, the sample SD) and are not part of the data block.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-12-17650-s001.xlsx [Sheet1], column 'Weight (g)' | `np.random.seed(0)`, then `np.random.normal(1.63134, 0.06504, 12)` | — | 0–11 | 12 of 12 |
| F1B2 | peerj-12-17650-s001.xlsx [Sheet1], column 'True density (g/cm3)' | `np.random.seed(0)`, then `np.random.normal(0.80378, 0.02169, 12)` | — | 0–11 | 12 of 12 |
| F2B1 | peerj-12-17650-s001.xlsx [Sheet1], column 'Specific surface area (m2/g)' | `np.random.seed(4)`, then `np.random.normal(4.27976, 0.22847, 12)` | — | 2–11 | 10 of 10 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PeerJ-2024-PMC11216191-10.7717--peerj.17650-luffa-sponge-properties.csv` | Sheet1 of S1, transcribed (12 rows, 7 columns) |
| `replay.py` | regenerates the columns with NumPy, writes `compare.csv`, exits non-zero on a mismatch |
| `compare.csv` | published, generated, diff and reproduced flag for every cell |
| `checks.py` | the numbered observations above |
| `supp_S2_table2_raw.csv`, `supp_S3_fig2_raw.csv` | S2 and S3 (CC BY), transcribed for `checks.py` |
| `screen/` | inputs and saved output of the detector's CPU screens |
| `requirements.txt`, `.gitignore` | `numpy`; `sources/` is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This work was supported by the King Mongkut’s Institute of Technology Ladkrabang Research fund (KREF116101 and KRF046008). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

"""Consistency checks that need no generator beyond the replay recipe in replay.py.

Run after replay.py (reads compare.csv).  Prints numbered observations.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'PeerJ-2024-PMC11216191-10.7717--peerj.17650-luffa-sponge-properties.csv', encoding='utf-8')))
cmp_ = list(csv.DictReader(open(HERE / 'compare.csv', encoding='utf-8')))
COLS = [c for c in rows[0] if c != 'LS number (Replication)']
pub = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
gen = {c: np.array([float(r[f'{c}_generated']) for r in cmp_]) for c in COLS}
W, TV, BV, TD, BD, PO, SA = (pub[c] for c in COLS)

print('1. Table 1 recomputed from the 12 published rows (mean +- sample SD, as the sheet\'s STDEV formula)')
t1 = {'Weight (g)': '1.68 +- 0.06', 'True density (g/cm3)': '0.82 +- 0.02', 'Bulk density (g/cm3)': '(2.48 +- 0.05)e-2',
      'Porosity (%)': '54.55 +- 3.44', 'Specific surface area (m2/g)': '4.24 +- 0.17'}
for c, t in t1.items():
    print(f'   {c}: mean {pub[c].mean():.5f}, SD {pub[c].std(ddof=1):.5f}   (Table 1 prints {t})')

print('2. The same summary from the generated (unrounded) values, SD with ddof=0 and ddof=1')
for c in t1:
    g = gen[c]
    print(f'   {c}: mean {g.mean():.5f}, SD(ddof=0) {g.std():.5f}, SD(ddof=1) {g.std(ddof=1):.5f}')

print('3. Weight and True density come from one stream (seed 0): they are an exact linear function of each other')
print(f'   Pearson r (Weight, True density) over the 12 published rows = {np.corrcoef(W, TD)[0, 1]:.7f}')

print('4. Derived columns')
print(f'   True volume == round(Weight / True density, 2): {int((np.round(W / TD, 2) == TV).sum())} of 12 rows')
print(f'   True density == round(Weight / True volume, 4): {int((np.round(W / TV, 4) == TD).sum())} of 12 rows (so the volume is not the source of the density)')
print(f'   Bulk volume == round(Weight / Bulk density, 2): {int((np.round(W / BD, 2) == BV).sum())} of 12 rows')
print(f'   Bulk density == round(Weight / Bulk volume, 4): {int((np.round(W / BV, 4) == BD).sum())} of 12 rows')

print('5. Cells that differ from the recipe: digit-level comparison of the printed strings')
for r in cmp_:
    for c in ('Porosity (%)', 'Specific surface area (m2/g)'):
        if r[f'{c}_reproduced'] == '0':
            p = f"{float(r[f'{c}_published']):.4f}"
            g = f"{float(r[f'{c}_generated']):.4f}"
            nd = sum(a != b for a, b in zip(p, g))
            print(f"   {c}, {r['LS number (Replication)']}: published {r[f'{c}_published']} vs generated {g}: {nd} character(s) differ, diff {r[f'{c}_diff']}")

print('6. Effect of those five cells on the Table 1 statistics')
for c, t in (('Porosity (%)', '54.55 +- 3.44'), ('Specific surface area (m2/g)', '4.24 +- 0.17')):
    p, g = pub[c], gen[c]
    print(f'   {c}: published cells mean {p.mean():.4f} SD {p.std(ddof=1):.4f}; generated cells mean {g.mean():.4f} SD {g.std(ddof=1):.4f}; Table 1 prints {t}')
mask = np.array([r['Porosity (%)_reproduced'] == '1' for r in cmp_])
print(f'   Porosity, the 9 reproduced rows only: published mean {PO[mask].mean():.4f} SD {PO[mask].std(ddof=1):.4f}')

print('7. Number of decimals printed in each column (published strings)')
for c in COLS:
    dec = sorted({len(r[c].split(".")[1]) if "." in r[c] else 0 for r in rows})
    print(f'   {c}: {dec}')

print('8. Seed scan: how well does each column follow a standardised normal stream of each seed 0-199?')
print('   (best |r| over seeds 0-199, numpy RandomState(seed).standard_normal(12), the first 12 draws; r=1 means an exact affine match)')
for c in COLS:
    best = max(((abs(np.corrcoef(np.random.RandomState(s).standard_normal(12), pub[c])[0, 1]), s) for s in range(200)))
    second = sorted(((abs(np.corrcoef(np.random.RandomState(s).standard_normal(12), pub[c])[0, 1]), s) for s in range(200)))[-2]
    print(f'   {c}: best seed {best[1]} (|r| = {best[0]:.4f}); next best seed {second[1]} (|r| = {second[0]:.3f})')
print('   True volume and Bulk volume match no seed: they are derived (check 4).')

# --- other supplementary files of the paper (S2 = Table 2 raw data, S3 = Figure 2 raw data) ---
s2 = list(csv.reader(open(HERE / 'supp_S2_table2_raw.csv', encoding='utf-8')))
t2 = {  # Table 2 printed values: mean +- SD per system (planktonic, LS-AAB, LSK-AAB)
    'Final acetic acid (g/L)': [(54.00, 0.30), (57.25, 0.40), (59.00, 0.40)],
    'Acetic acid produced (g/L)': [(9.00, 0.30), (12.25, 0.40), (14.00, 0.40)],
    'Acetification rate (g/L∙d)': [(1.13, 0.05), (2.45, 0.04), (3.33, 0.05)],
    '- Planktonic cells in medium': [(0.91, 0.002), (0.94, 0.001), (0.95, 0.002)],
    '- Absorbed cells': [None, (2.40, 0.04), (3.50, 0.07)],
    'BC produced (mg/L)': [None, (25.0, 2.0), (37.0, 3.0)],
    'Dissolved oxygen (ppm)': [(4.12, 0.20), (2.98, 0.20), (2.53, 0.10)],
}
print('9. Supplementary file S2 (raw data for Table 2): replicate triplets against the Table 2 mean +- SD')
n = nm = nsym = 0
for r in s2[1:]:
    if r[0] not in t2:
        continue
    for g in range(3):
        if t2[r[0]][g] is None:
            continue
        v = np.array([float(x) for x in r[1 + 3 * g:4 + 3 * g]])
        n += 1
        mean_ok = abs(v.mean() - t2[r[0]][g][0]) < 1e-9 and abs(v.std(ddof=1) - t2[r[0]][g][1]) < 1e-9
        sym = abs(v[0] - v.mean()) < 1e-9 and abs(v[1] + v[2] - 2 * v[0]) < 1e-9
        nm += mean_ok
        nsym += sym
print(f'   {n} triplets with a printed mean +- SD: {nm} have exactly that mean and sample SD; '
      f'{nsym} have the form (m, m + d, m - d) or (m, m - d, m + d), i.e. Rep1 is the mean and Rep2, Rep3 are symmetric about it')

print('10. Supplementary file S3 (raw data for Figure 2): Replicate 3 against the mean of Replicates 1 and 2')
s3 = list(csv.DictReader(open(HERE / 'supp_S3_fig2_raw.csv', encoding='utf-8')))
for var in ('Acidity', 'Ethanol'):
    d = np.array([abs(float(r[f'{var} Rep3']) - (float(r[f'{var} Rep1']) + float(r[f'{var} Rep2'])) / 2) for r in s3])
    print(f'   {var}: {len(d)} rows; |Rep3 - mean(Rep1, Rep2)| <= 0.0005 in {int((d <= 0.0005 + 1e-12).sum())} rows, '
          f'exactly equal (to 1e-9) in {int((d <= 1e-9).sum())}; median |difference| {np.median(d):.4f}')

"""Regenerate the Sheet1 values of peerj-12-17650-s001.xlsx (Table 1 raw data) with NumPy only.

Recipe (one function per column):
    z      = np.random.RandomState(seed).standard_normal(12)
    z      = (z - z.mean()) / z.std()            # population SD (ddof=0)
    column = round(mean + sd * z, 4)             # mean, sd = the Table 1 mean and SD

Weight and True density share seed 0; Bulk density seed 2; Porosity seed 3; Specific surface
area seed 4.  True volume and Bulk volume are derived from the rounded columns:
    True volume (cm3) = round(Weight / True density, 2)
    Bulk volume (cm3) = round(Weight / Bulk density, 2)

Writes compare.csv (published, generated, diff for every cell).  Exit status is non-zero
unless every claimed cell equals the published value at its printed precision.  Cells that
do not reproduce are listed as "not reproduced" and are not counted as claimed.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = HERE / 'PeerJ-2024-PMC11216191-10.7717--peerj.17650-luffa-sponge-properties.csv'
N = 12


def standardised(seed):
    z = np.random.RandomState(seed).standard_normal(N)
    return (z - z.mean()) / z.std()          # np.std: ddof=0


# column -> (seed, target mean, target SD, decimals)
SCALED = {
    'Weight (g)': (0, 1.68, 0.06, 4),
    'True density (g/cm3)': (0, 0.82, 0.02, 4),
    'Bulk density (g/cm3)': (2, 0.0248, 0.0005, 4),
    'Porosity (%)': (3, 54.6, 3.4, 4),
    'Specific surface area (m2/g)': (4, 4.24, 0.17, 4),
}

# unrounded generator output of the scaled columns
raw = {c: m + s * standardised(seed) for c, (seed, m, s, dp) in SCALED.items()}
gen = {c: np.round(v, dp) for c, v, dp in ((c, raw[c], SCALED[c][3]) for c in SCALED)}
# derived columns use the rounded values
rawd = {
    'True volume (cm3)': gen['Weight (g)'] / gen['True density (g/cm3)'],
    'Bulk volume (cm3)': gen['Weight (g)'] / gen['Bulk density (g/cm3)'],
}
DEC = {c: SCALED[c][3] for c in SCALED}
DEC.update({'True volume (cm3)': 2, 'Bulk volume (cm3)': 2})
raw.update(rawd)

# Cells the screen/this analysis could NOT reproduce (see README, "Not explained"):
# generated value differs from the published one at the printed precision. They are
# reported but not claimed.
rows = list(csv.DictReader(open(CSV, encoding='utf-8')))
ids = [r['LS number (Replication)'] for r in rows]
cols = [c for c in rows[0] if c != 'LS number (Replication)']
out = [{'LS number (Replication)': i} for i in ids]
tally = {}
for c in cols:
    g = raw[c]
    dp = DEC[c]
    k = tally.setdefault(c, [0, 0])
    for i, r in enumerate(rows):
        pub = float(r[c])
        gv = float(g[i])
        d = pub - gv
        ok = round(gv, dp) == round(pub, dp)
        k[0] += ok
        k[1] += 1
        out[i][f'{c}_published'] = r[c]
        out[i][f'{c}_generated'] = repr(gv)
        out[i][f'{c}_diff'] = '0' if d == 0 else f'{d:.2e}'
        out[i][f'{c}_reproduced'] = '1' if ok else '0'

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

tot_ok = tot = 0
bad = []
for c, (k_ok, k_n) in tally.items():
    print(f'{c}: {k_ok} of {k_n} cells reproduced')
    tot_ok += k_ok
    tot += k_n
    for i, r in enumerate(out):
        if r[f'{c}_reproduced'] == '0':
            bad.append(f"  not reproduced: {c}, {r['LS number (Replication)']}: published {r[f'{c}_published']}, generated {float(r[f'{c}_generated']):.4f}")
print('\n'.join(bad))
print(f'\n{tot_ok} of {tot} cells reproduced ({tot - tot_ok} listed under "Not explained").')
# claimed = every cell not listed in EXPECTED_MISSES below
EXPECTED_MISSES = {
    ('Porosity (%)', 'Replication 1'), ('Porosity (%)', 'Replication 2'), ('Porosity (%)', 'Replication 6'),
    ('Specific surface area (m2/g)', 'Replication 1'), ('Specific surface area (m2/g)', 'Replication 2'),
}
missed = {(c, r['LS number (Replication)']) for c in cols for r in out if r[f'{c}_reproduced'] == '0'}
claimed = tot - len(EXPECTED_MISSES)
reproduced_claimed = tot_ok
print(f'{reproduced_claimed} of {claimed} claimed cells reproduced; the {len(EXPECTED_MISSES)} cells above are not claimed.')
sys.exit(0 if missed == EXPECTED_MISSES else 1)

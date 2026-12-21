"""Compare monthly flow reports by missed dose count."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
def read_table(name):
    with (root / 'data' / name).open() as source:
        return list(csv.DictReader(source))


flows = read_table('flow_intensity.csv')
months = []
for pill in read_table('pill_use.csv'):
    if pill['pill_used'] == '0':
        continue
    entries = [r for r in flows if r['month'] == pill['month']]
    # Prefer reported intensity when two episodes start in one month.
    rating = min(entries, key=lambda r: r['intensity_source'] != 'reported')
    months.append({**pill, **rating})

fig, ax = plt.subplots(figsize=(9, 3.6))
ax.set(xlim=(-3, 10), ylim=(-1.3, 2))
ax.axis('off')
ink, accent = '#193449', '#00766b'
ax.text(-2.9, 1.55, 'Very light or absent flow', fontsize=18, weight='bold', color=ink)
ax.text(-2.9, 1.12, 'Each circle represents one month with a recorded flow rating.', color=ink)
for missed, label in enumerate(['No missed doses', '1+ missed doses']):
    group = [r for r in months if (int(r['missed_pills']) > 0) == missed]
    reports = [r for r in group if r['intensity_source'] == 'reported']
    low = sum(r['bleeding_intensity'] in ('none', 'very_light') for r in reports)
    n = len(reports)
    print(label, f'{low}/{n} reported, {low}/{len(group)} including assumptions')
    y = 0.45 - missed
    ax.text(-2.9, y, label, va='center', fontsize=12, color=ink)
    for j in range(n):
        ax.scatter(1+j, y, s=530, color=accent if j < low else '#d6e1e8')
    ax.text(6.2, y, f'{low} of {n}   ({low/n:.0%})', va='center', weight='bold', fontsize=13, color=ink)
for x, color, label in [(-2.7, accent, 'Very light or absent'), (2, '#d6e1e8', 'Normal or heavy')]:
    ax.scatter(x, -1.16, color=color, s=110)
    ax.text(x+0.35, -1.16, label, va='center', color=ink)
fig.savefig(root / 'flow.png', dpi=170, bbox_inches='tight')

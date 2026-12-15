"""Makes board.csv: an illustrative export from the RVW integration team's board.
Seeded, so the same file comes out every time. Not real RVW data."""
import csv, random
from datetime import date, timedelta

random.seed(20261215)
first, end = date(2026, 8, 3), date(2026, 11, 29)
kinds = ['story'] * 7 + ['bug'] * 2 + ['enabler']
rows, n, d = [], 300, first
while d <= end - timedelta(days=4):
    for _ in range(6):                           # about six items start a week
        n += 1
        start = d + timedelta(days=random.randint(0, 4))
        kind = random.choice(kinds)
        days = max(2, int(random.triangular(4, 70, 18)))   # most finish in 2-5 weeks, a few drag on
        if kind == 'enabler':
            days += 14                           # enablers wait on another team
        finish = start + timedelta(days=days)
        if finish < date(2026, 10, 5):
            continue                             # finished before the export window
        rows.append([f'RVW-{n}', kind, start.isoformat(), finish.isoformat() if finish <= end else ''])
    d += timedelta(days=7)
with open('board.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'type', 'started', 'finished'])
    w.writerows(rows)

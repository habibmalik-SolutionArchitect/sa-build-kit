"""Flow measures from a board export, and a check of Little's law.
Usage: python3 flow.py board.csv"""
import csv, sys
from datetime import date, timedelta
from statistics import mean, quantiles

START, END = date(2026, 10, 5), date(2026, 11, 29)      # an eight-week window
days = (END - START).days + 1
items = list(csv.DictReader(open(sys.argv[1])))
for i in items:
    i['s'] = date.fromisoformat(i['started'])
    i['f'] = date.fromisoformat(i['finished']) if i['finished'] else None

done = [i for i in items if i['f'] and START <= i['f'] <= END]
cycle = [(i['f'] - i['s']).days for i in done]
wip_daily = [sum(1 for i in items if i['s'] <= d and (i['f'] is None or i['f'] > d))
             for d in (START + timedelta(n) for n in range(days))]
weeks = days / 7
throughput = len(done) / weeks
wip = mean(wip_daily)

print(f'Window: {START} to {END} ({days} days, {weeks:.0f} weeks)')
print(f'Items finished in window:   {len(done)}')
print(f'Throughput:                 {throughput:.1f} items a week')
print(f'Average WIP (daily count):  {wip:.1f} items')
print(f'Average cycle time:         {mean(cycle):.1f} days = {mean(cycle) / 7:.1f} weeks')
print(f"Little's law, WIP / throughput = {wip / throughput:.1f} weeks")
print(f'85th percentile cycle time: {quantiles(cycle, n=100)[84]:.0f} days')
print('Oldest items still in progress (work item age on the last day):')
for i in sorted((i for i in items if i['f'] is None), key=lambda i: i['s'])[:3]:
    print(f"  {i['id']}  {i['type']:<7}  started {i['started']}  age {(END - i['s']).days} days")

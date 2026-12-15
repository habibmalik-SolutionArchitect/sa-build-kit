"""Every figure on the P02-T01 page, computed. Prices: register row 'Azure Container Apps
consumption prices' (UK South, US$, 1 Dec 2026), converted at £1 = US$1.30."""
import json
R = 1.30
VCPU_ACTIVE, MEM_ACTIVE, IDLE = 0.000034, 0.000004, 0.000004   # US$ per second
MONTH_S = 730 * 3600                                               # 2,628,000 s
m = json.load(open('/home/claude/p02t01/cap/measure2.json'))
def med(k): return m[k]['start_median']
out = {}
for k in m:
    out[k] = dict(start=med(k), first=sorted(m[k]['first_ms'])[2], p50=m[k]['warm_p50_ms'],
                  p99=m[k]['warm_p99_ms'], idle=m[k]['mem_idle'], loaded=m[k]['mem_loaded'])
print(json.dumps(out, indent=1))
print('java/node start ratio', round(med('hello-java')/med('hello-node'),1))
print('java/python start ratio', round(med('hello-java')/med('hello-python'),1))
# Spring: 3.499 s in app at 1 CPU, 1.548 at 2 CPUs
print('spring 1cpu/2cpu', round(3.499/1.548,2))
# JVM heap default
print('heap', 134217728/2**20, 'MiB = 25% of 512')
# Container Apps active replica cost per month
def active(v, g): return (v*VCPU_ACTIVE + g*MEM_ACTIVE) * MONTH_S
def idle(v, g): return (v*IDLE + g*IDLE) * MONTH_S
for v,g in [(0.25,0.5),(0.5,1.0),(1.0,2.0)]:
    a=active(v,g); print(f'active {v} vCPU {g} GiB: US${a:.2f} = £{a/R:.2f}')
i=idle(0.5,1.0); print(f'idle 0.5/1: US${i:.2f} = £{i/R:.2f}')
small, big = active(0.25,0.5)/R, active(0.5,1.0)/R
print(f'12 services x2 replicas, diff per month £{24*(big-small):.2f}, year £{24*(big-small)*12:.2f}')
print('24 replicas small', round(24*small,2), 'big', round(24*big,2))
# scale-to-zero: cold start penalty, requests waiting
# Java 0.5 vCPU estimate not measured; measured 1 CPU 4.54 s
# Dependency counts
print('npm prod packages', 66-1, 'all', 79-1)
print('maven tree deps', 39, 'jars packed', 34, 'MB', round(19951472/1e6,1))
print('python packages in image', 15-1)  # pip list includes pip itself
# image deltas
sizes={'python':(217242205,259159149),'java':(475196629,513690919),'dotnet':(341774374,341977036),'node':(367996398,379623524)}
for k,(b,a) in sizes.items(): print(k,'base MB',round(b/1e6),'app adds MB',round((a-b)/1e6,1))
# m3 formatting
print(472345//1000, 472345%1000)

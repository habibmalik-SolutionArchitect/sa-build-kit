import sys, collections, statistics, re, csv

FIELDS = ["src","type","title","spec","sen","ir35","rate","salary","clear","sectors","loc","skills","certs","len"]

def load(path):
    rows, seen = [], set()
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("ERR") or line.count("|") < 13:
            continue
        p = line.split("|")
        r = dict(zip(FIELDS, p[:14]))
        key = (r["title"].lower(), r["rate"], r["salary"], r["skills"])
        if key in seen:          # duplicate re-posts of the same advert
            continue
        seen.add(key)
        r["skills"] = set(filter(None, r["skills"].split("+")))
        r["certs"] = set(filter(None, r["certs"].split("+")))
        r["sectors"] = set(filter(None, r["sectors"].split("+")))
        r["loc"] = set(filter(None, r["loc"].split("+")))
        try: r["len"] = int(r["len"])
        except: r["len"] = 0
        rows.append(r)
    return rows

def day_rate(s):
    n = [int(x.replace(",", "")) for x in re.findall(r"(\d[\d,]{2,4})", s)]
    n = [x for x in n if 200 <= x <= 2000]
    return sum(n)/len(n) if n else None

def salary(s):
    m = re.findall(r"£\s?(\d{2,3}),?(\d{3})", s)
    if m:
        v = int(m[0][0] + m[0][1])
        return v if 25000 <= v <= 250000 else None
    m = re.findall(r"£\s?(\d{2,3})k", s, re.I)
    return int(m[0]) * 1000 if m else None

def pct(n, d): return f"{100*n/d:.0f}%" if d else "-"

def ci(n, d):
    # 95% margin of error for a proportion, in percentage points
    if not d: return "-"
    p = n/d
    return f"±{100*1.96*(p*(1-p)/d)**0.5:.0f}"

def report(rows, label):
    n = len(rows)
    out = [f"## {label} (n={n})"]
    c = collections.Counter(r["spec"] for r in rows)
    out.append("Specialism (from title): " + ", ".join(f"{k} {v} ({pct(v,n)})" for k, v in c.most_common()))
    c = collections.Counter(r["sen"] for r in rows)
    out.append("Seniority: " + ", ".join(f"{k} {v} ({pct(v,n)})" for k, v in c.most_common()))
    sk = collections.Counter(s for r in rows for s in r["skills"])
    out.append("Skills: " + ", ".join(f"{k} {v} ({pct(v,n)} {ci(v,n)})" for k, v in sk.most_common()))
    ce = collections.Counter(s for r in rows for s in r["certs"])
    out.append("Certs: " + ", ".join(f"{k} {v} ({pct(v,n)})" for k, v in ce.most_common()))
    se = collections.Counter(s for r in rows for s in r["sectors"])
    out.append("Sectors: " + ", ".join(f"{k} {v} ({pct(v,n)})" for k, v in se.most_common()))
    cl = collections.Counter(r["clear"] or "none" for r in rows)
    out.append("Clearance: " + ", ".join(f"{k} {v} ({pct(v,n)})" for k, v in cl.most_common()))
    lo = collections.Counter(s for r in rows for s in r["loc"])
    out.append("Location: " + ", ".join(f"{k} {v} ({pct(v,n)})" for k, v in lo.items()))
    ir = collections.Counter(r["ir35"] for r in rows if r["ir35"])
    st = sum(ir.values())
    out.append(f"IR35 stated {st}: " + ", ".join(f"{k} {v} ({pct(v,st)})" for k, v in ir.items()))
    rates = sorted(x for x in (day_rate(r["rate"]) for r in rows if r["rate"]) if x)
    if rates:
        q = statistics.quantiles(rates, n=4) if len(rates) > 3 else [rates[0]]*3
        out.append(f"Day rate n={len(rates)}: median £{statistics.median(rates):.0f}, IQR £{q[0]:.0f}-£{q[2]:.0f}")
    sal = sorted(x for x in (salary(r["salary"]) for r in rows if r["salary"]) if x)
    if sal:
        q = statistics.quantiles(sal, n=4) if len(sal) > 3 else [sal[0]]*3
        out.append(f"Salary n={len(sal)}: median £{statistics.median(sal):,.0f}, IQR £{q[0]:,.0f}-£{q[2]:,.0f}")
    return "\n".join(out)

def by_spec_skills(rows):
    out = ["## Skills by specialism (share of that specialism's adverts)"]
    keys = ["int","evt","apim","ipaas","sec","data","ai","azure","aws","iac","code","togaf","road","gov_auth","ea","erp","mig","stake","hld","lead","presales"]
    groups = collections.defaultdict(list)
    for r in rows: groups[r["spec"]].append(r)
    out.append("spec|n|" + "|".join(keys))
    for g, rs in sorted(groups.items(), key=lambda x: -len(x[1])):
        out.append(f"{g}|{len(rs)}|" + "|".join(pct(sum(k in r["skills"] for r in rs), len(rs)) for k in keys))
    return "\n".join(out)

EXCLUDE = re.compile(r"\bSoC\b|aircraft|asic|^(lead |principal |staff )?systems? architect|virtual desktop engineer|technical specialist|data migration consultant|java technical lead|test (manager|architect)|\btest architect", re.I)

def clean(rows):
    out = []
    for r in rows:
        t = r["title"]
        if EXCLUDE.search(t) or "architect" not in t.lower():
            continue
        # re-classify specialism where the title regex missed a vendor or keyword
        if re.search(r"sailpoint|okta|cyberark|devsecops|\bsoc\b analyst", t, re.I): r["spec"] = "security"
        if re.search(r"data cent(re|er)", t, re.I): r["spec"] = "cloud_infra"
        if re.search(r"\bML\b|machine learning", t): r["spec"] = "ai"
        if re.search(r"integrat", t, re.I) and r["spec"] in ("software", "generic"): r["spec"] = "integration"
        if re.search(r"revenue cloud|quote-to-cash", t, re.I): r["spec"] = "ent_apps"
        # clearance named only in the title
        if not r["clear"]:
            if re.search(r"\b(e?DV)\b", t): r["clear"] = "DV"
            elif re.search(r"\bSC\b|NPPV", t): r["clear"] = "SC"
        # adverts listed as permanent but quoting a day rate or IR35 are contracts
        if r["type"] == "permanent" and (r["rate"] or r["ir35"]): r["type"] = "contract"
        out.append(r)
    return out

if __name__ == "__main__":
    rows = load(sys.argv[1])
    rows = [r for r in rows if r["len"] >= 600]   # drop pages that failed to load
    rows = clean(rows)
    con = [r for r in rows if r["type"] == "contract"]
    per = [r for r in rows if r["type"] == "permanent"]
    print(f"Total usable adverts after de-duplication: {len(rows)}\n")
    print(report(rows, "All adverts")); print()
    print(report(con, "Contract")); print()
    print(report(per, "Permanent")); print()
    gen = [r for r in con if r["spec"] in ("generic","technical")]
    print(report(gen, "Contract, generic Solution/Technical Architect titles")); print()
    reg = [r for r in con if "lon" not in r["loc"]]
    print(report(reg, "Contract, outside London or remote")); print()
    print(by_spec_skills(rows))

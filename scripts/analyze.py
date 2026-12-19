#!/usr/bin/env python3
"""Agreement between AI coding pass A and pass B, adjudication merge, descriptive results.
Usage: analyze.py <coding_dir> <corpus_csv> <out_dir>"""
import json, csv, sys, os, math, glob
from collections import Counter
cdir, corpus, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
def load(pattern):
    d = {}
    for f in sorted(glob.glob(os.path.join(cdir, pattern))):
        for l in open(f):
            if l.strip():
                r = json.loads(l); d[r['paper_id']] = r
    return d
A, B = load('passA/*.jsonl'), load('passB/*.jsonl')
ADJ = load('adjudication/*.jsonl')
meta = {r['paper_id']: r for r in csv.DictReader(open(corpus))}
ids = [p for p in meta if p in A and p in B]

def simple_design(codes):
    return int(any(int(c) in (1,2,3,4,5,6,7,14) for c in str(codes).split(';') if c.strip() != ''))
FIELDS = {  # name: (getter, kind)
 'Has Human Study': (lambda r: int(r['F1_human_study']), 'cat'),
 'Quantitative Evidence': (lambda r: int(r['F2_quantitative']), 'cat'),
 'Qualitative Evidence': (lambda r: int(r['F3_qualitative']), 'cat'),
 'Design Category (primary)': (lambda r: int(r['F4_design_primary']), 'cat'),
 'Design Category (simple)': (lambda r: simple_design(r['F4_design_codes']), 'cat'),
 'Number of Pages': (lambda r: int(r['F5_pages']), 'num'),
 'Number of Empirical Pages': (lambda r: int(r['F6_empirical_pages']), 'num'),
 'Formal Description': (lambda r: int(r['F7_formal_description']), 'cat'),
 'Formal Reasoning': (lambda r: int(r['F8_formal_reasoning']), 'cat'),
 'WWC (0/1/2)': (lambda r: int(r['F9_wwc']), 'cat'),
 'WWC (simple)': (lambda r: int(int(r['F9_wwc']) > 0), 'cat'),
}
REF2014 = {'Has Human Study': ('0.933','97.2'), 'Quantitative Evidence': ('0.775','88.9'),
 'Qualitative Evidence': ('0.507','77.8'), 'Design Category (primary)': ('0.384','47.2'),
 'Design Category (simple)': ('0.579','86.1'), 'Number of Pages': ('0.990 (r)',''),
 'Number of Empirical Pages': ('0.925 (r)',''), 'Formal Description': ('n/a','100'),
 'Formal Reasoning': ('n/a','100'), 'WWC (0/1/2)': ('0.488','77.8'), 'WWC (simple)': ('0.723','88.9')}
def kappa(x, y):
    n = len(x); po = sum(a == b for a, b in zip(x, y)) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / n / n
    return (po, None if pe == 1 else (po - pe) / (1 - pe))
def kappa_ci(x, y, reps=2000, seed=1):
    import random
    rnd = random.Random(seed); n = len(x); ks = []
    for _ in range(reps):
        s = [rnd.randrange(n) for _ in range(n)]
        k = kappa([x[i] for i in s], [y[i] for i in s])[1]
        if k is not None: ks.append(k)
    ks.sort()
    return (ks[int(.025*len(ks))], ks[int(.975*len(ks))]) if len(ks) > 100 else (None, None)
def pearson(x, y):
    n = len(x); mx, my = sum(x)/n, sum(y)/n
    sxy = sum((a-mx)*(b-my) for a, b in zip(x, y)); sx = math.sqrt(sum((a-mx)**2 for a in x)); sy = math.sqrt(sum((b-my)**2 for b in y))
    return sxy / (sx*sy) if sx and sy else None
rows = []
for name, (g, kind) in FIELDS.items():
    x = [g(A[p]) for p in ids]; y = [g(B[p]) for p in ids]
    if kind == 'cat':
        po, k = kappa(x, y); lo, hi = kappa_ci(x, y) if k is not None else (None, None)
        prevA = sum(1 for v in x if v != 0)
        rows.append([name, f'{k:.3f}' if k is not None else 'n/a', f'[{lo:.2f}, {hi:.2f}]' if lo is not None else '', f'{100*po:.1f}', f'{prevA}/{len(x)} (A), {sum(1 for v in y if v != 0)}/{len(y)} (B) nonzero', *REF2014[name]])
    else:
        r = pearson(x, y); exact = sum(a == b for a, b in zip(x, y))
        rows.append([name, f'{r:.3f} (r)', '', f'{100*exact/len(x):.1f} exact', f'mean {sum(x)/len(x):.1f} (A), {sum(y)/len(y):.1f} (B)', *REF2014[name]])
with open(os.path.join(out, 'agreement.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['field','kappa_or_r','kappa_95ci_bootstrap','raw_agreement_pct','prevalence','kappa_2014_human','raw_2014_human']); w.writerows(rows)
# disagreements
dis = {}
for p in ids:
    d = [n for n, (g, k) in FIELDS.items() if g(A[p]) != g(B[p])]
    if A[p]['F4_design_codes'] != B[p]['F4_design_codes'] and 'Design Category (primary)' not in d: d.append('Design codes (set)')
    if d: dis[p] = d
json.dump(dis, open(os.path.join(out, 'disagreements.json'), 'w'), indent=1)
# merged final codes: agreed values, else adjudicated
KEYS = ['F1_human_study','F2_quantitative','F3_qualitative','F4_design_codes','F4_design_primary','F5_pages','F6_empirical_pages','F7_formal_description','F8_formal_reasoning','F9_wwc']
final, changed = [], 0
for p in ids:
    r = {'paper_id': p, 'venue': meta[p]['venue'], 'year': meta[p]['year']}
    src = 'agreed'
    for k in KEYS:
        if str(A[p][k]) == str(B[p][k]): r[k] = A[p][k]
        elif p in ADJ: r[k] = ADJ[p][k]; src = 'adjudicated'
        else: r[k] = None; src = 'pending'
    r['source'] = src; r['attrition_decided_any'] = bool(A[p].get('attrition_decided_F9') or B[p].get('attrition_decided_F9') or (p in ADJ and ADJ[p].get('attrition_decided_F9')))
    final.append(r)
with open(os.path.join(out, 'final_codes.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(final[0].keys())); w.writeheader(); w.writerows(final)
# descriptive results on final set
res = []
def venue_stats(sub, label):
    n = len(sub)
    if n == 0 or any(r['source'] == 'pending' for r in sub): return [label, n] + ['pending'] * 9
    hs = sum(int(r['F1_human_study']) for r in sub); qn = sum(int(r['F2_quantitative']) for r in sub); ql = sum(int(r['F3_qualitative']) for r in sub)
    pages = sum(int(r['F5_pages']) for r in sub); emp = sum(int(r['F6_empirical_pages']) for r in sub)
    ds = [simple_design(r['F4_design_codes']) for r in sub]; wwc = [int(r['F9_wwc']) for r in sub]
    both = sum(1 for d, w in zip(ds, wwc) if d and w > 0)
    fd = sum(int(r['F7_formal_description']) for r in sub); fr = sum(int(r['F8_formal_reasoning']) for r in sub)
    return [label, n, f'{hs} ({100*hs/n:.1f}%)', f'{qn} ({100*qn/n:.1f}%)', f'{ql} ({100*ql/n:.1f}%)', pages, f'{emp} ({100*emp/pages:.1f}%)', f'{sum(ds)} ({100*sum(ds)/n:.1f}%)', f'{both} ({100*both/n:.1f}%)', f'{sum(wwc)/(2*n):.4f}', f'{fd}/{fr}']
for lab, f in [('PPIG 2024-2025', lambda r: r['venue']=='PPIG'), ('PLATEAU 2024-2025', lambda r: r['venue']!='PPIG'), ('All', lambda r: True)]:
    res.append(venue_stats([r for r in final if f(r)], lab))
with open(os.path.join(out, 'results_by_venue.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['venue','N','human_study','quantitative','qualitative','pages','empirical_pages','design_related','design_related_and_wwc_ge1','wwc_c','formal_desc/formal_reason']); w.writerows(res)
cat = Counter()
for r in final:
    if r['source'] != 'pending':
        for c in str(r['F4_design_codes']).split(';'):
            if c.strip(): cat[int(c)] += 1
with open(os.path.join(out, 'design_categories.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['category','papers_with_code']); w.writerows(sorted(cat.items()))
print('N compared', len(ids), 'disagreeing papers', len(dis))
for r in rows: print(r)
for r in res: print(r)
print(sorted(cat.items()))
# agreement by reading instrument (PPIG = web-fetch helper, PLATEAU = viewer text)
with open(os.path.join(out, 'agreement_by_venue.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['venue','field','kappa_or_r','raw_or_exact_pct','n'])
    for lab, sel in [('PPIG', lambda p: meta[p]['venue']=='PPIG'), ('PLATEAU', lambda p: meta[p]['venue']!='PPIG')]:
        sub = [p for p in ids if sel(p)]
        for name, (g, kind) in FIELDS.items():
            x = [g(A[p]) for p in sub]; y = [g(B[p]) for p in sub]
            if kind == 'cat':
                po, k = kappa(x, y); w.writerow([lab, name, f'{k:.3f}' if k is not None else 'n/a', f'{100*po:.1f}', len(sub)])
            else:
                r = pearson(x, y); w.writerow([lab, name, f'{r:.3f}', f'{100*sum(a==b for a,b in zip(x,y))/len(sub):.1f}', len(sub)])
# fields changed by adjudication, and the adjudicated value's agreement with each pass
chg = Counter()
for p in ids:
    if p in ADJ:
        for k in ADJ[p].get('decided_fields', []): chg[k] += 1
with open(os.path.join(out, 'adjudication_summary.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['field','papers_decided']); w.writerows(sorted(chg.items()))
print('adjudicated papers', sum(1 for p in ids if p in ADJ), 'decisions', sum(chg.values()), dict(chg))

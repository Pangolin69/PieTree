"""Simulated test data for PieTree 0.4: ASTRAL -t 2, Quartet Sampling, RAxML -f i (IC/ICA) and BUCKy.

The gene trees come from the same simulation as make_fixtures.py (NNI moves concentrated on four
short branches of a 14-taxon Solanaceae species tree, plus random collapsing). Each output file is
written in the exact format of the program it imitates:
  ASTRAL   WQInference.java, branch annotation 2:  '[q1=..;q2=..;q3=..;f1=..;f2=..;f3=..;pp1=..;pp2=..;pp3=..;QC=..;EN=..]'
  QS       quartetsampling tree_data.write_figtree and rep_data (node.scores.csv, node.counts.csv)
  RAxML    treeIO.c, -f i:  :branchlength[IC,ICA]
  BUCKy    bucky.C, the .concordance file sections
Usage: python3 make_support_fixtures.py OUTDIR [NGENES]
"""
import sys, os, math, random, itertools

OUT = sys.argv[1]
NG = sys.argv[2] if len(sys.argv) > 2 else "400"
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_fixtures.py")).read()
head = src[:src.index("os.makedirs(out,exist_ok=True)")]
sys.argv = ["x", OUT, NG]
g = {}
exec(head, g)
sp, G, L, ALL = g["sp"], g["G"], g["L"], g["ALL"]
leaves, clades, newick = g["leaves"], g["clades"], g["newick"]
random.seed(11)
NGENES = len(G)

def splits_of(t):
    s = set()
    for c in clades(t):
        if 1 < len(c) < len(ALL) - 1:
            s.add(c)
            s.add(ALL - c)
    return s

GS = [splits_of(t) for t in G]

def quartet_topology(gs, a, b, c, d):
    """0 if ab|cd, 1 if ac|bd, 2 if ad|bc, None if unresolved in this gene tree."""
    for s in gs:
        if a in s and b in s and c not in s and d not in s: return 0
        if c in s and d in s and a not in s and b not in s: return 0
        if a in s and c in s and b not in s and d not in s: return 1
        if b in s and d in s and a not in s and c not in s: return 1
        if a in s and d in s and b not in s and c not in s: return 2
        if b in s and c in s and a not in s and d not in s: return 2
    return None

# species tree as nested dicts with parents, unrooted view: four sides around each internal branch
def with_parents(n, p=None):
    n["p"] = p
    if n["ch"]:
        for c in n["ch"]: with_parents(c, n)
with_parents(sp)
internal = []
def walk(n):
    if n["ch"]:
        if n["p"] is not None: internal.append(n)
        for c in n["ch"]: walk(c)
walk(sp)

def sides(n):
    """L1, L2 below the branch, R1, R2 above it (sibling side and the rest)."""
    if len(n["ch"]) != 2: return None
    L1, L2 = frozenset(leaves(n["ch"][0])), frozenset(leaves(n["ch"][1]))
    p = n["p"]
    sibs = [c for c in p["ch"] if c is not n]
    if p["p"] is None:
        # child of the root: the other root child stands in for "sibling and rest"
        other = sibs[0]
        if other["ch"] and len(other["ch"]) == 2:
            R1, R2 = frozenset(leaves(other["ch"][0])), frozenset(leaves(other["ch"][1]))
        else:
            return None
    else:
        R1 = frozenset(x for s in sibs for x in leaves(s))
        R2 = ALL - L1 - L2 - R1
    if not R1 or not R2: return None
    return L1, L2, R1, R2

# the root is bifurcating, so its two child branches are one split; keep only the first
seen = set()
branches = []
for n in internal:
    side = frozenset(leaves(n))
    key = side if "Capsicum_annuum" not in side else ALL - side
    if key in seen or len(side) < 2 or len(ALL - side) < 2: continue
    s = sides(n)
    if s is None: continue
    seen.add(key)
    branches.append((n, side, s))

def fmt2g(x):
    return "NA" if x == "NA" else "{:.2g}".format(x)

def unrooted_newick(label_of, lengths, terminal_lengths=True, length_fmt="%g"):
    """The species tree written unrooted (root removed, trifurcation), like ASTRAL and RAxML do."""
    a, b = sp["ch"]
    big, small = (a, b) if len(leaves(a)) >= len(leaves(b)) else (b, a)
    def rec(n):
        if not n["ch"]:
            s = n["name"]
            if terminal_lengths and n["bl"] is not None: s += ":" + (length_fmt % n["bl"])
            return s
        s = "(" + ",".join(rec(c) for c in n["ch"]) + ")" + label_of(n)
        bl = lengths(n)
        if bl is not None: s += ":" + (length_fmt % bl)
        return s
    kids = [rec(c) for c in small["ch"]] + [rec(big)] if small["ch"] else [rec(small)] + [rec(c) for c in big["ch"]]
    return "(" + ",".join(kids) + ");"

# ---------------------------------------------------------------- ASTRAL -t 2
astral = {}
lam = 0.5
def local_pp(n1, n2, n3):
    """Local posterior probability of each topology, integrating the branch length with an exponential prior."""
    def loglik(a, b, c, t):
        p1 = 1 - 2.0 / 3.0 * math.exp(-t); p2 = math.exp(-t) / 3.0
        return a * math.log(p1) + (b + c) * math.log(p2) - lam * t
    out = []
    for a, b, c in ((n1, n2, n3), (n2, n1, n3), (n3, n1, n2)):
        ts = [0.0005 + i * 0.01 for i in range(1500)]
        ls = [loglik(a, b, c, t) for t in ts]
        m = max(ls)
        out.append(m + math.log(sum(math.exp(x - m) for x in ls)))
    m = max(out)
    w = [math.exp(x - m) for x in out]
    return [x / sum(w) for x in w]

for n, side, (L1, L2, R1, R2) in branches:
    f = [0.0, 0.0, 0.0]
    nq = 0
    for a in L1:
        for b in L2:
            for c in R1:
                for d in R2:
                    nq += 1
                    for gs in GS:
                        t = quartet_topology(gs, a, b, c, d)
                        if t is not None: f[t] += 1
    f = [x / nq for x in f]
    en = sum(f)
    q = [x / en for x in f]
    pp = local_pp(*f)
    cu = -math.log(1.5 * (1 - min(q[0], 0.995))) if q[0] > 1 / 3 else 0.0
    astral[id(n)] = (q, f, pp, nq, en, cu)

def astral_label(n):
    v = astral.get(id(n))
    if v is None: return ""
    q, f, pp, nq, en, cu = v
    return "'[q1=%r;q2=%r;q3=%r;f1=%r;f2=%r;f3=%r;pp1=%r;pp2=%r;pp3=%r;QC=%d;EN=%r]'" % (
        q[0], q[1], q[2], f[0], f[1], f[2], pp[0], pp[1], pp[2], nq, en)

os.makedirs(f"{OUT}/astral", exist_ok=True)
with open(f"{OUT}/astral/astral_annotated_t2.tre", "w") as fo:
    fo.write(unrooted_newick(astral_label, lambda n: astral[id(n)][5] if id(n) in astral else None, terminal_lengths=False) + "\n")
with open(f"{OUT}/astral/gene_trees.treefile", "w") as fo:
    for t in G: fo.write(newick(t, lengths=False) + ";\n")

# ---------------------------------------------------------------- Quartet Sampling
REPS = 200
qs_rows, qs_counts, qs_label = [], [], {}
k = 0
def qs_walk(n):
    global k
    if n["ch"] and n["p"] is not None and id(n) in {id(b[0]) for b in branches}:
        k += 1
        qs_label[id(n)] = "QS%d" % k
    if n["ch"]:
        for c in n["ch"]: qs_walk(c)
qs_walk(sp)
qs_scores = {}
for n, side, (L1, L2, R1, R2) in branches:
    counts = {0: 0, 1: 0, 2: 0, 3: 0}
    for r in range(REPS):
        a, b, c, d = random.choice(sorted(L1)), random.choice(sorted(L2)), random.choice(sorted(R1)), random.choice(sorted(R2))
        gs = GS[random.randrange(NGENES)]
        t = quartet_topology(gs, a, b, c, d)
        if t is None or random.random() < 0.04:  # unresolved, or below the likelihood cutoff
            counts[3] += 1
        else:
            counts[t] += 1
    total = float(counts[0] + counts[1] + counts[2]); utotal = total + counts[3]
    freqs = [counts[x] / total for x in (0, 1, 2)]
    nc = sum(1 for x in freqs if x > 0)
    qc = 1.0
    if nc > 1: qc += sum(fr * math.log(fr, nc) if fr > 0 else 0.0 for fr in freqs)
    if counts[0] < max(counts[1], counts[2]): qc *= -1
    qd = (1.0 - abs(counts[1] - counts[2]) / (counts[1] + counts[2])) if counts[1] + counts[2] > 0 else "NA"
    qi = 1.0 - counts[3] / utotal
    lab = qs_label[id(n)]
    qs_scores[id(n)] = (freqs[0], qc, qd, qi)
    qs_rows.append([lab, freqs[0], qc, qd, qi, "NA", "NA", round(random.uniform(0.5, 9.0), 6), REPS, ""])
    qs_counts.append([lab, counts[0], counts[1], counts[2],
                      "((%s,%s),(%s,%s));" % (a, b, c, d), "((%s,%s),(%s,%s));" % (a, c, b, d), "((%s,%s),(%s,%s));" % (a, d, c, b)])
qf = {x: round(random.uniform(0.55, 0.95), 2) for x in L}

def rooted_newick(label_of, leaf_extra=lambda x: ""):
    def rec(n):
        if not n["ch"]:
            return n["name"] + leaf_extra(n["name"]) + ":" + str(n["bl"] if n["bl"] is not None else 0.0)
        s = "(" + ",".join(rec(c) for c in n["ch"]) + ")" + label_of(n)
        return s + ":" + str(n["bl"] if n["bl"] is not None else 0.0)
    return "(" + ",".join(rec(c) for c in sp["ch"]) + ")"

def fig_label(n):
    if id(n) not in qs_scores: return ""
    f0, qc, qd, qi = qs_scores[id(n)]
    lab = qs_label[id(n)]
    return "[&label={},freq={},qc={},qd={},qi={},reps={},score={}/{}/{}]".format(
        lab, fmt2g(f0), fmt2g(qc), fmt2g(qd), fmt2g(qi), fmt2g(REPS), fmt2g(qc), fmt2g(qd), fmt2g(qi))

os.makedirs(f"{OUT}/quartet_sampling", exist_ok=True)
with open(f"{OUT}/quartet_sampling/RESULT.labeled.tre.figtree", "w") as fo:
    fo.write("#NEXUS\nbegin trees;\n\n")
    fo.write("\ttree tree1 = [&R] {};\n\n".format(rooted_newick(fig_label, lambda x: "[&qf={}]".format(qf[x]))))
    fo.write("end;\n\n\n\nbegin figtree;\n\n\tset appearance.branchColorAttribute=\"freq\";\n\tset nodeLabels.displayAttribute=\"label\";\nend;\n\n")
with open(f"{OUT}/quartet_sampling/RESULT.labeled.tre", "w") as fo:
    fo.write(rooted_newick(lambda n: qs_label.get(id(n), "")) + ";")
with open(f"{OUT}/quartet_sampling/RESULT.node.scores.csv", "w") as fo:
    fo.write("node_label,freq0,qc,qd,qi,qf,qdsig,diff,num_replicates,notes\n")
    for r in qs_rows: fo.write(",".join(str(x) for x in r) + "\n")
with open(f"{OUT}/quartet_sampling/RESULT.node.counts.csv", "w") as fo:
    fo.write("node_label\tcount0\tcount1\tcount2\ttopo0\ttopo1\ttopo2\n")
    for r in qs_counts: fo.write("\t".join(str(x) for x in r) + "\n")

# ---------------------------------------------------------------- RAxML -f i (IC, ICA)
freq = {}
for gs in GS:
    for s in gs:
        if "Capsicum_annuum" not in s: freq[s] = freq.get(s, 0) + 1
def compatible(x, y):
    return x <= y or y <= x or not (x & y)
icv = {}
for n, side, _ in branches:
    key = side if "Capsicum_annuum" not in side else ALL - side
    fb = freq.get(key, 0)
    conf = sorted((v for s, v in freq.items() if not compatible(s, key) and v > 0), reverse=True)
    fc = conf[0] if conf else 0
    if fb + fc == 0:
        ic, ica = 0.0, 0.0
    else:
        p = fb / (fb + fc); q = 1 - p
        ic = 1 + sum(x * math.log2(x) for x in (p, q) if x > 0)
        if fc > fb: ic = -ic
        allv = [fb] + [v for v in conf if v >= 0.05 * NGENES]
        tot = sum(allv); m = len(allv)
        if m > 1:
            ica = math.log(m, m) + sum((v / tot) * math.log(v / tot, m) for v in allv if v > 0)
        else:
            ica = 1.0
        if fc > fb: ica = -ica
    icv[id(n)] = (ic, ica)
os.makedirs(f"{OUT}/internode_certainty", exist_ok=True)
with open(f"{OUT}/internode_certainty/RAxML_IC_Score_BranchLabels.solanum", "w") as fo:
    def lengths(n): return n["bl"] if n["bl"] is not None else 0.0
    def rec(n):
        if not n["ch"]: return "%s:%8.20f" % (n["name"], n["bl"] or 0.0)
        s = "(" + ",".join(rec(c) for c in n["ch"]) + ")"
        if id(n) in icv: return s + ":%8.20f[%1.3f,%1.3f]" % (lengths(n), icv[id(n)][0], icv[id(n)][1])
        return s + ":%8.20f" % lengths(n)
    a, b = sp["ch"]
    big, small = (a, b) if len(leaves(a)) >= len(leaves(b)) else (b, a)
    parts = [rec(c) for c in small["ch"]] + [rec(big)]
    fo.write("(" + ",".join(parts) + "):0.0;\n")
with open(f"{OUT}/internode_certainty/gene_trees.treefile", "w") as fo:
    for t in G: fo.write(newick(t, lengths=False) + ";\n")

# ---------------------------------------------------------------- BUCKy .concordance
num = {name: i + 1 for i, name in enumerate(L)}
first = L[0]
def bucky_set(s):
    s = s if first in s else ALL - s
    left = sorted(num[x] for x in s); right = sorted(num[x] for x in ALL - s)
    return "{" + ",".join(map(str, left)) + "|" + ",".join(map(str, right)) + "}"
def cf_line(s, cf):
    sd = math.sqrt(max(cf * (1 - cf), 0.0025) / NGENES) * 2.2
    lo, hi = max(0.0, cf - 1.96 * sd), min(1.0, cf + 1.96 * sd)
    gcf = cf * 0.97 + 0.01
    glo, ghi = max(0.0, gcf - 3.0 * sd), min(1.0, gcf + 3.0 * sd)
    return "%s %.3f(%.3f,%.3f) %.3f(%.3f,%.3f)\t%.3f" % (bucky_set(s), cf, lo, hi, gcf, glo, ghi, sd / 6)
prim = []
for n, side, _ in branches:
    key = side if "Capsicum_annuum" not in side else ALL - side
    prim.append((key, freq.get(key, 0) / NGENES))
prim.sort(key=lambda x: -x[1])
prim_keys = {k for k, _ in prim}
others = sorted(((s, v / NGENES) for s, v in freq.items() if s not in prim_keys and v / NGENES > 0.05), key=lambda x: -x[1])
def topo():
    def rec(n):
        if not n["ch"]: return str(num[n["name"]])
        return "(" + ",".join(rec(c) for c in n["ch"]) + ")"
    a, b = sp["ch"]
    big, small = (a, b) if len(leaves(a)) >= len(leaves(b)) else (b, a)
    return "(" + ",".join([rec(c) for c in small["ch"]] + [rec(big)]) + ");"
def topo_cf():
    def rec(n):
        if not n["ch"]: return str(num[n["name"]]) + ":1.000"
        side = frozenset(leaves(n)); key = side if "Capsicum_annuum" not in side else ALL - side
        return "(" + ",".join(rec(c) for c in n["ch"]) + "):%.3f" % (freq.get(key, 0) / NGENES)
    a, b = sp["ch"]
    big, small = (a, b) if len(leaves(a)) >= len(leaves(b)) else (b, a)
    return "(" + ",".join([rec(c) for c in small["ch"]] + [rec(big)]) + ");"
os.makedirs(f"{OUT}/bucky", exist_ok=True)
with open(f"{OUT}/bucky/solanum.concordance", "w") as fo:
    fo.write("translate\n")
    for i, name in enumerate(L):
        fo.write(" %d %s%s\n" % (i + 1, name, "," if i < len(L) - 1 else ";"))
    fo.write("Population Tree:\n" + topo() + "\n\n")
    fo.write("Primary Concordance Tree Topology:\n" + topo() + "\n\n")
    fo.write("Population Tree, With Branch Lengths In Estimated Coalescent Units:\n" + topo() + "\n\n")
    fo.write("Primary Concordance Tree with Sample Concordance Factors:\n" + topo_cf() + "\n\n")
    fo.write("Splits in the Primary Concordance Tree: sample-wide and genome-wide mean CF (95% credibility), SD of mean sample-wide CF across runs\n")
    for s, cf in prim: fo.write(cf_line(s, cf) + "\n")
    fo.write("\nSplits NOT in the Primary Concordance Tree but with estimated CF > 0.050:\n")
    for s, cf in others: fo.write(cf_line(s, cf) + "\n")
    fo.write("\nAverage SD of mean sample-wide CF: 0.004\n\nAll Splits:\n")
    for s, cf in prim + others: fo.write(bucky_set(s) + "\n")
print("wrote", OUT, "with", NGENES, "gene trees and", len(branches), "internal branches")

"""Simulated test data for PieTree: IQ-TREE 3 concordance factors and PhyParts.

Gene trees are copies of a fixed 14-taxon Solanaceae species tree, each perturbed by 0 to 3 random
nearest-neighbour interchanges (five times more likely on four short branches) and by collapsing
every internal branch with probability 0.12. From these gene trees the script writes
  IQ-TREE 3  concord_gcf.cf.stat/.cf.branch and concord_scfl.cf.stat/.cf.branch (iqtree3 tree/discordance.cpp)
  PhyParts   out.concon.tre, out.hist, out.hist.alts, out.node.key (phyparts CladeMapper.java)
  species.treefile (ML tree with SH-aLRT/UFBoot labels) and genes.treefile (the gene trees)
gCF/gDF and the PhyParts counts are computed from the gene trees. sCF/sDF, SH-aLRT and UFBoot are
invented, because no alignments are simulated.

Usage: python3 make_fixtures.py OUTDIR [NGENES] [rich]
  NGENES  number of gene trees (default 120)
  rich    any third argument draws 0 to 6 NNI moves per gene tree instead of 0 to 3
"""
import random, itertools, os, sys
random.seed(7)
out = sys.argv[1]
NGENES = int(sys.argv[2]) if len(sys.argv) > 2 else 120
NOISE = [0,0,1,1,1,2,2,3] if len(sys.argv) <= 3 else [0,1,2,3,4,5,6]
# species tree (rooted on outgroup Jaltomata), nested tuples, with branch lengths
SP = "((Jaltomata_procumbens:0.09,(((Solanum_lycopersicum:0.012,Solanum_pimpinellifolium:0.010):0.006,(Solanum_pennellii:0.02,Solanum_habrochaites:0.018):0.004):0.03,((Solanum_tuberosum:0.008,(Solanum_chacoense:0.006,Solanum_commersonii:0.007):0.002):0.025,((Solanum_americanum:0.015,Solanum_nigrum:0.013):0.02,(Solanum_dulcamara:0.04,Solanum_melongena:0.05):0.003):0.007):0.01):0.06):0.0,(Capsicum_annuum:0.07,Lycianthes_biflora:0.08):0.03);"
def parse(s):
    s=s.strip().rstrip(';'); i=0
    def node():
        nonlocal i
        if s[i]=='(':
            i+=1; ch=[node()]
            while s[i]==',': i+=1; ch.append(node())
            i+=1  # )
        else:
            ch=None
        st=i
        while i<len(s) and s[i] not in ',();': i+=1
        tok=s[st:i]; name,_,bl = tok.partition(':')
        return {'ch':ch,'name':name,'bl':float(bl) if bl else None}
    return node()
def leaves(n): return [n['name']] if n['ch'] is None else [x for c in n['ch'] for x in leaves(c)]
def clades(n, acc=None):
    if acc is None: acc=[]
    if n['ch']:
        acc.append(frozenset(leaves(n)))
        for c in n['ch']: clades(c,acc)
    return acc
def copy(n): return {'ch':[copy(c) for c in n['ch']] if n['ch'] else None,'name':n['name'],'bl':n['bl']}
def internal_with_parent(n, p=None, acc=None):
    if acc is None: acc=[]
    if n['ch']:
        if p is not None: acc.append((n,p))
        for c in n['ch']: internal_with_parent(c,n,acc)
    return acc
def nni(t, hot):
    cand=internal_with_parent(t)
    # prefer nodes whose clade is in the hot list (short branches)
    w=[5 if frozenset(leaves(v)) in hot else 1 for v,p in cand]
    v,p=random.choices(cand,weights=w)[0]
    sibs=[c for c in p['ch'] if c is not v]
    if not sibs: return
    s=random.choice(sibs); k=random.randrange(len(v['ch']))
    vi=p['ch'].index(s); v['ch'][k], p['ch'][vi] = s, v['ch'][k]
def collapse(n, prob):
    if not n['ch']: return
    for c in n['ch']: collapse(c,prob)
    new=[]
    for c in n['ch']:
        if c['ch'] and random.random()<prob: new.extend(c['ch'])
        else: new.append(c)
    n['ch']=new
def newick(n, lab=None, lengths=True):
    if n['ch'] is None: s=n['name']
    else:
        s='('+','.join(newick(c,lab,lengths) for c in n['ch'])+')'
        if lab: s+=lab(n)
    if lengths and n['bl'] is not None: s+=':%g'%n['bl']
    return s
sp=parse(SP); L=sorted(leaves(sp)); ALL=frozenset(L)
hot=[frozenset(['Solanum_americanum','Solanum_nigrum','Solanum_dulcamara','Solanum_melongena']),
     frozenset(['Solanum_dulcamara','Solanum_melongena']),
     frozenset(['Solanum_chacoense','Solanum_commersonii']),
     frozenset(['Solanum_pennellii','Solanum_habrochaites'])]
G=[]
for g in range(NGENES):
    t=copy(sp)
    for _ in range(random.choice(NOISE)): nni(t,hot)
    collapse(t, 0.12)
    G.append(t)
os.makedirs(out,exist_ok=True)
with open(f'{out}/genes.treefile','w') as f:
    for t in G: f.write(newick(t,lengths=False)+';\n')
gclades=[set(clades(t)) for t in G]
def splitkey(c):
    c=frozenset(c); return c if 'Capsicum_annuum' not in c else ALL-c
gsplits=[{splitkey(c) for c in cs if 1<len(c)<len(L)-1} for cs in gclades]
# ---------- IQ-TREE style: unrooted tree printed from first taxon, internal branch IDs
def unroot_from(n, first):
    # make a trifurcating unrooted representation rooted at the parent of `first`; good enough to print
    return n
sp_nodes=internal_with_parent(sp)
inner=[]  # (clade, quartet subtrees A,B | C,D)
def children_sets(v): return [frozenset(leaves(c)) for c in v['ch']]
parent={}
def setpar(n,p=None):
    if n['ch']:
        for c in n['ch']: parent[id(c)]=n; setpar(c,n)
setpar(sp)
for v,p in sp_nodes:
    S=frozenset(leaves(v))
    if not (1<len(S)<len(L)-1): continue
    if p is sp and len(sp['ch'])==2:
        # root-adjacent: the two root children share one split; keep only the larger side
        other=[c for c in sp['ch'] if c is not v][0]
        if len(leaves(other))>len(S): continue
        A,B=children_sets(v); C,D=children_sets(other) if other['ch'] else (frozenset([other['name']]),frozenset())
    else:
        A,B=children_sets(v)[:2]
        sib=[frozenset(leaves(c)) for c in p['ch'] if c is not v][0]
        C=sib; D=ALL-S-C
    inner.append((S,A,B,C,D))
random.shuffle(inner)
def gcf_row(S,A,B,C,D):
    k=splitkey(S); alt1=splitkey(A|C); alt2=splitkey(A|D)
    gN=len(G); c=sum(k in s for s in gsplits); d1=sum(alt1 in s for s in gsplits); d2=sum(alt2 in s for s in gsplits)
    p=gN-c-d1-d2
    r=lambda x: round(x/gN*10000)/100
    return dict(gCF=r(c),gCF_N=c,gDF1=r(d1),gDF1_N=d1,gDF2=r(d2),gDF2_N=d2,gDFP=r(p),gDFP_N=p,gN=gN)
def scf_row(gc):
    base=gc['gCF']*0.55+30+random.uniform(-6,6); base=max(20,min(96,base))
    rest=100-base; a=rest*random.uniform(0.35,0.65); b=rest-a
    sN=round(random.uniform(180,420),2)
    r2=lambda x: round(x*100)/100
    return dict(sCF=r2(base),sCF_N=r2(base*sN/100),sDF1=r2(a),sDF1_N=r2(a*sN/100),sDF2=r2(b),sDF2_N=r2(b*sN/100),sN=sN)
ufb={S:random.choice([100,100,100,99,97,92,85,74,61]) for S,*_ in inner}
alrt={S:round(min(100,ufb[S]-random.uniform(0,12)),1) for S,*_ in inner}
def write_iq(prefix, cols, rows, ids):
    # cf.branch: internal node labels are IDs
    def lab(n):
        S=splitkey(leaves(n)); return str(ids.get(S,'')) if S in ids else ''
    X,Y=sp['ch']  # print unrooted as IQ-TREE does: trifurcation at X
    ys=newick(Y,lab)
    with open(prefix+'.cf.branch','w') as f: f.write('('+','.join(newick(c,lab) for c in X['ch'])+','+ys+');\n')
    with open(prefix+'.cf.stat','w') as f:
        f.write("# Concordance factor statistics\n# This file can be read in MS Excel or in R with command:\n")
        f.write(f"#   tab=read.table('{os.path.basename(prefix)}.cf.stat',header=TRUE)\n# Columns are tab-separated with following meaning:\n#   ID: Branch ID\n")
        for c in cols: f.write(f"#   {c}: ...\n")
        f.write("#   Label: Existing branch label\n#   Length: Branch length\n")
        f.write('ID\t'+'\t'.join(cols)+'\tLabel\tLength\n')
        for S,row in rows:
            f.write(str(ids[S])+'\t'+'\t'.join(str(row[c]) if row.get(c) is not None else 'NA' for c in cols)+f'\t{alrt[S]}/{ufb[S]}\t{0.01:.6g}\n')
gcols=['gCF','gCF_N','gDF1','gDF1_N','gDF2','gDF2_N','gDFP','gDFP_N','gN']
scols=['sCF','sCF_N','sDF1','sDF1_N','sDF2','sDF2_N','sN']
grows=[(S,gcf_row(S,A,B,C,D)) for S,A,B,C,D in inner]
gmap=dict(grows)
srows=[(S,scf_row(gmap[S])) for S,*_ in inner]
ids1={S:i+len(L) for i,(S,*_) in enumerate(inner)}
ids2={S:i+len(L)+3 for i,(S,*_) in enumerate(reversed(inner))}  # different numbering in the second run
write_iq(f'{out}/concord_gcf', gcols, grows, ids1)
write_iq(f'{out}/concord_scfl', scols, srows, ids2)
# plain ML tree with SH-aLRT/UFBoot labels
with open(f'{out}/species.treefile','w') as f:
    f.write(newick(sp, lambda n: (f"{alrt[splitkey(leaves(n))]}/{ufb[splitkey(leaves(n))]}" if splitkey(leaves(n)) in ufb else ''))+';\n')
# ---------- PhyParts style (rooted clades of the mapping tree, preorder, root skipped)
pre=[]
def preorder(n):
    if n['ch']:
        pre.append(n)
        for c in n['ch']: preorder(c)
preorder(sp); pre=pre[1:]
conc={}; conf={}; hist={}
for v in pre:
    S=frozenset(leaves(v)); c=0; k=0; alts={}
    for cs in gclades:
        if S in cs: c+=1; continue
        # sorted so that ties between equally small conflicting clades break the same way on every run
        bad=sorted((x for x in cs if (x&S) and not (x<=S) and not (S<=x) and len(x)>1), key=lambda x:(len(x),sorted(x)))
        if bad:
            k+=1
            a=min(bad,key=len); alts[a]=alts.get(a,0)+1
    conc[id(v)]=c; conf[id(v)]=k; hist[id(v)]=(c,list(alts.values()),c+k,alts)
def lab_count(d): return lambda n: str(d[id(n)]) if id(n) in d else ''
with open(f'{out}/out.concon.tre','w') as f:
    f.write(newick(sp,lab_count(conc),lengths=False)+';\n'+newick(sp,lab_count(conf),lengths=False)+';\n')
    f.write(newick(sp,lambda n: '0.5' if id(n) in conc else '',lengths=False)+';\n')
with open(f'{out}/out.node.key','w') as fk, open(f'{out}/out.hist','w') as fh, open(f'{out}/out.hist.alts','w') as fa:
    for i,v in enumerate(pre):
        fk.write(f"{i} {newick(v,lengths=False)}\n")
        c,al,tot,alts=hist[id(v)]
        fh.write(f"Node{i},{float(c)}"+''.join(f",{float(x)}" for x in al)+f",{tot}\n")
        for a,nn in alts.items(): fa.write(f"alt for {i} ({nn}):{','.join(sorted(a))} {','.join(sorted(ALL-a))}\n")
print('genes',len(G),'inner',len(inner),'pre',len(pre))

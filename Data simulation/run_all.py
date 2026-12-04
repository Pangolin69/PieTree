"""Regenerate the whole PieTree "Test files" folder (folders 1 to 9) in one go.

Usage: python3 run_all.py [OUTDIR]        (default: ./Test files)

Runs the three simulation scripts into a scratch folder and copies their outputs into the same
nine folders that ship with PieTree. The "Expected figures" folder is not made here, because those
PDFs are drawn by PieTree itself from these files.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "Test files")
PY = sys.executable


def run(*args):
    subprocess.run([PY, *args], check=True, stdout=subprocess.DEVNULL)


def put(folder, src_dir, names, rename=None):
    dest = os.path.join(OUT, folder)
    os.makedirs(dest, exist_ok=True)
    for n in names:
        shutil.copy(os.path.join(src_dir, n), os.path.join(dest, (rename or {}).get(n, n)))


with tempfile.TemporaryDirectory() as tmp:
    s1 = os.path.join(tmp, "solanum")          # 120 gene trees, 0 to 3 NNI moves each
    s6 = os.path.join(tmp, "solanum_rich")     # 600 gene trees, 0 to 6 NNI moves each
    sup = os.path.join(tmp, "support")         # 400 gene trees for ASTRAL, QS, IC and BUCKy
    fmt = os.path.join(tmp, "formats")
    run(os.path.join(HERE, "make_fixtures.py"), s1, "120")
    run(os.path.join(HERE, "make_fixtures.py"), s6, "600", "rich")
    run(os.path.join(HERE, "make_support_fixtures.py"), sup, "400")
    run(os.path.join(HERE, "make_format_fixtures.py"), os.path.join(s6, "species.treefile"), fmt)

    iq = ["concord_gcf.cf.stat", "concord_gcf.cf.branch", "concord_scfl.cf.stat", "concord_scfl.cf.branch"]
    pp = ["out.concon.tre", "out.hist", "out.hist.alts", "out.node.key"]
    put("1 IQ-TREE gCF and sCF", s1, iq)
    put("2 PhyParts", s6, ["species.treefile"] + pp)
    put("3 Everything together", s6, ["species.treefile"] + iq + pp)
    put("4 ASTRAL tree with posterior probabilities", s6, iq)
    put("4 ASTRAL tree with posterior probabilities", os.path.join(HERE, "static"), ["astral_species_tree.tre"])
    put("5 Tree formats", fmt, sorted(os.listdir(fmt)))
    put("5 Tree formats", s1, ["genes.treefile"], {"genes.treefile": "120_gene_trees.treefile"})
    for folder, sub in [("6 ASTRAL quartet support", "astral"), ("7 Quartet Sampling", "quartet_sampling"),
                        ("8 Internode certainty", "internode_certainty"), ("9 BUCKy", "bucky")]:
        d = os.path.join(sup, sub)
        put(folder, d, sorted(os.listdir(d)))

print("Test files written to", OUT)

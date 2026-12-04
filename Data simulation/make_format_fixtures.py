"""Tree-format test files for PieTree (Test files folder 5).

Rewrites one IQ-TREE species tree in three other forms that PieTree must read:
  species_tree_no_branch_lengths.tre   Newick with support labels but no branch lengths
  species_tree_quoted_names.tre        Newick in which two taxon names are in single quotes
  species_tree_figtree.nex             NEXUS with a translate table and FigTree-style [&...] comments

Usage: python3 make_format_fixtures.py SPECIES_TREEFILE OUTDIR
SPECIES_TREEFILE is normally species.treefile written by make_fixtures.py with 600 rich gene trees.
"""
import os, re, sys

src, out = sys.argv[1], sys.argv[2]
tree = open(src).read().strip()
os.makedirs(out, exist_ok=True)

# no branch lengths: drop every ":number"
with open(os.path.join(out, "species_tree_no_branch_lengths.tre"), "w") as f:
    f.write(re.sub(r":[0-9.eE+-]+", "", tree) + "\n")

# quoted names: put two of the taxon names in single quotes
quoted = tree
for name in ("Solanum_americanum", "Solanum_nigrum"):
    quoted = quoted.replace(name + ":", "'" + name + "':")
with open(os.path.join(out, "species_tree_quoted_names.tre"), "w") as f:
    f.write(quoted + "\n")

# NEXUS: numbered taxa via a translate table, support also given as [&alrt=..,ufboot=..]
names = sorted(re.findall(r"[(,]([A-Za-z_]+):", tree))
num = {n: str(i + 1) for i, n in enumerate(names)}
body = re.sub(r"([(,])([A-Za-z_]+):", lambda m: m.group(1) + num[m.group(2)] + ":", tree)
body = re.sub(r"\)([0-9.]+)/([0-9.]+):",
              lambda m: f")[&alrt={m.group(1)},ufboot={m.group(2)}]{m.group(1)}/{m.group(2)}:", body)
with open(os.path.join(out, "species_tree_figtree.nex"), "w") as f:
    f.write("#NEXUS\nbegin taxa;\n  dimensions ntax=%d;\nend;\n\nbegin trees;\n  translate\n" % len(names))
    f.write(",\n".join(f"    {num[n]} {n}" for n in names) + "\n  ;\n")
    f.write(f"  tree tree_1 = [&R] {body}\nend;\n")

# Simulated test data for PieTree

These scripts generate the files in PieTree's `Test files` folder. They let anyone rebuild the test data, inspect how it was made, or make larger or noisier sets for their own testing.

The data are simulated to test PieTree, not to say anything about biology. They show that PieTree reads each program's output format and draws sensible pies. They should not be used to compare concordance measures with each other, because several of the values are approximations or invented (see the table below).

## Requirements

Python 3 with nothing beyond the standard library (`random`, `itertools`, `math`). Tested with Python 3.13 on Linux. No phylogenetics library, coalescent simulator or sequence simulator is used.

## Quick start

```bash
python3 run_all.py "Test files"
```

This writes folders 1 to 9, the same layout that ships with PieTree. The `Expected figures` folder is not made here, because PieTree itself draws those PDFs from these files.

The random seeds are fixed, so every run gives identical files on any computer.

## The scripts

| Script | What it writes | Test files folders |
|---|---|---|
| `make_fixtures.py OUTDIR [NGENES] [rich]` | IQ-TREE 3 `concord_gcf` and `concord_scfl` `.cf.stat` and `.cf.branch`; PhyParts `out.concon.tre`, `out.hist`, `out.hist.alts` and `out.node.key`; `species.treefile`; `genes.treefile` | 1 to 5 |
| `make_support_fixtures.py OUTDIR [NGENES]` | ASTRAL `-t 2` annotated tree; Quartet Sampling `RESULT.*` files; RAxML `-f i` IC/ICA tree; BUCKy `.concordance` | 6 to 9 |
| `make_format_fixtures.py SPECIES_TREEFILE OUTDIR` | The same species tree without branch lengths, with quoted taxon names, and as NEXUS with a translate table | 5 |
| `run_all.py [OUTDIR]` | Runs all three and arranges the output into folders 1 to 9 | 1 to 9 |
| `static/astral_species_tree.tre` | Hand-written ASTRAL tree with local posterior probabilities and coalescent branch lengths | 4 |

`make_fixtures.py` is run twice by `run_all.py`. The first run uses 120 gene trees with 0 to 3 NNI moves each (folder 1 and the gene trees in folder 5). The second uses 600 gene trees with 0 to 6 NNI moves each (folders 2, 3 and 4 and the species tree in folder 5). `make_support_fixtures.py` uses 400 gene trees with 0 to 3 moves each. Raise NGENES to test PieTree on larger sets.

Each output file follows the format written by the original program, checked against its source code. These sources were iqtree3 `tree/discordance.cpp`, phyparts `CladeMapper.java`, ASTRAL `WQInference.java`, quartetsampling `tree_data.py` and `rep_data.py`, standard-RAxML `treeIO.c` and BUCKy `bucky.C`.

## How the gene trees are simulated

The starting point is a fixed 14-taxon Solanaceae species tree. It contains tomatoes, potatoes, the Morelloid clade and eggplant in *Solanum*, rooted with *Jaltomata*, *Capsicum* and *Lycianthes*. Its branch lengths were chosen by hand.

Each gene tree is a copy of this tree that is disturbed in two ways. First it receives a random number of nearest-neighbour interchanges (NNI). These are five times more likely on four short branches, so that conflict concentrates there as it would around rapid radiations. The four branches are the Morelloid clade with *dulcamara* and *melongena*, *dulcamara* with *melongena*, *chacoense* with *commersonii*, and *pennellii* with *habrochaites*. Then every internal branch is collapsed with probability 0.12, imitating weakly supported nodes that were collapsed before the analysis.

This is not a coalescent simulation. No sequences are evolved and no multispecies coalescent model is assumed. Conflict sits where the script puts it.

## What is computed and what is invented

| Output | How it is made | Status |
|---|---|---|
| IQ-TREE gCF, gDF1, gDF2, gDFP | Share of gene trees containing each branch, each of its two NNI alternatives, or neither | Computed (gDFP also contains unresolved gene trees) |
| IQ-TREE sCF, sDF1, sDF2 | Drawn around the gCF with random noise | Invented, as no alignments exist |
| SH-aLRT and UFBoot | Drawn at random from plausible values | Invented |
| PhyParts | Concordant and conflicting gene trees for each clade, and how often each alternative clade occurs | Computed |
| ASTRAL `-t 2` q1, q2, q3, f1, f2, f3, QC, EN | Counted over every quartet around each branch in all gene trees | Computed |
| ASTRAL pp1, pp2, pp3 | A numerical version of the local posterior probability formula with prior λ = 0.5 | Approximation, not ASTRAL's code |
| Quartet Sampling | 200 replicates per branch, each a random quartet scored against a random gene tree rather than a likelihood test on an alignment. Replicates whose gene tree leaves the quartet unresolved, and a further random 4%, count as uninformative. QC, QD and QI then use the Quartet Sampling formulas | Approximation |
| Internode certainty | Bipartition frequencies followed by the IC and ICA formulas of Salichos and Rokas | Computed, not with RAxML's code |
| BUCKy CF | Share of gene trees containing each split | Computed |
| BUCKy 95% credibility intervals and genome-wide CF | Placed around the sample-wide CF | Invented, as no MCMC is run |
| ASTRAL tree in folder 4 | Written by hand | Illustrative values |

## Agreement with the files released with PieTree 0.4.0

Running `run_all.py` reproduces the 0.4.0 `Test files` byte for byte in folders 1 and 4 to 9. In folders 2 and 3, `out.hist` and `out.hist.alts` differ for four of the twelve clades. At each of those clades a single conflicting gene tree is credited to a different alternative clade. Concordant counts, conflicting totals and all other files are identical.

This happened because the 0.4.0 files were generated before ties between equally small conflicting clades were broken in a fixed order. Before that fix the result depended on Python's hash order. The scripts here are deterministic, and future releases will ship their output.

## Making realistic test data

For data that can be defended under a coalescent model, simulate gene trees under the multispecies coalescent with [SimPhy](https://github.com/adamallo/SimPhy) or [msprime](https://tskit.dev/msprime/). Then evolve alignments along them with [AliSim](http://www.iqtree.org/doc/AliSim) or [Seq-Gen](https://github.com/rambaut/Seq-Gen), and run IQ-TREE, PhyParts, ASTRAL, Quartet Sampling, RAxML and BUCKy on the results.

## Licence and citation

MIT, as for PieTree (see `LICENSE`). If you use these scripts, please cite PieTree.

Poczai P (2027) PieTree: an interactive desktop application for mapping concordance and conflict onto phylogenetic trees. Journal of Molecular Evolution, submitted.

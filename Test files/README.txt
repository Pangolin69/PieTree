PieTree test files
==================

These files let you try every part of PieTree. They are SIMULATED data: gene trees made by
random rearrangements of a 14-taxon Solanaceae tree. The numbers are not real results.

The quickest start needs no files at all. In PieTree choose Help > Open example data.

To use a folder here, open PieTree, select all the files in the folder and drop them on the
PieTree window (or on the PieTree icon on a Mac). You can also load them from the toolbar with
Open tree, IQ-TREE CF, PhyParts and More support. The folder "Expected figures" shows what each test gives
when drawn from the command line.

1 IQ-TREE gCF and sCF
   Two concordance tables made the way IQ-TREE 3 makes them, a gCF run and a separate sCFl run.
   Their branch IDs differ on purpose, to show that PieTree joins them by clade.
   Drop all four files. You get the IQ-TREE tree with gCF pies and an sCF outer ring, and the
   SH-aLRT/UFBoot support values back on the branches.
   Then try: select the Capsicum and Lycianthes clade and press Root here; Ladderize; change the
   pie colours in the side panel; set "Below branch" to "gCF count of decisive genes".

2 PhyParts
   A species tree and PhyParts output (-a 1) for 600 gene trees.
   Drop all the files. When PieTree asks how many gene trees were used, type 600.
   Then try: set "Node numbers" to "PhyParts node IDs", tick "Size pies by informative genes or
   sites", and right-click node 0, 1 or 7 and choose Add conflict chart.

3 Everything together
   The same tree with gCF, sCF and PhyParts output. Drop all the files and type 600 when asked.
   Then try: Pie = PhyParts, Second pie = gCF; under "gCF and sCF plot" choose "Right of the
   tree" and tick "Number the points"; File > Export gCF and sCF plot saves the plot on its own.

4 ASTRAL tree with posterior probabilities
   An ASTRAL-style species tree with local posterior probabilities (0 to 1) and no terminal
   branch lengths, plus the gCF and sCF tables.
   Drop all the files. In the side panel set "gCF and sCF plot" to show, choose
   "Local PP (ASTRAL)" under "Colour by" and keep "Last value". The points are coloured by PP.

5 Tree formats
   The same tree as NEXUS with a translate table and FigTree annotations, without branch lengths
   (drawn as a cladogram), with quoted taxon names, and the 120 gene trees as a multi-tree file
   (PieTree opens the first tree). Open each with Open tree.

6 ASTRAL quartet support
   An ASTRAL tree written with -t 2: every branch carries q1, q2 and q3 (the share of quartets
   supporting the main topology and its two alternatives), local posterior probabilities and EN.
   Open the tree file (or drop it). The pies show q1, q2 and q3; the branch labels show the local
   posterior probability. Then try: Below branch = "ASTRAL quartet support q1 (%)".

7 Quartet Sampling
   Output of Quartet Sampling (Pease et al. 2018) for 200 replicates per branch:
   RESULT.labeled.tre.figtree, RESULT.labeled.tre, RESULT.node.scores.csv and
   RESULT.node.counts.csv. Drop all the files (or open any one of them). The pies show
   concordant, major discordant, minor discordant and uninformative quartets; the labels show
   QC/QD/QI. Then try: Node numbers = "Quartet Sampling node labels".

8 Internode certainty
   A RAxML_IC_Score_BranchLabels file as written by raxmlHPC -f i, with IC and ICA on every
   internal branch, and the gene trees it was computed from. Open the IC file. Each pie shows the
   share of the branch against its most frequent conflicting bipartition implied by its IC; the
   labels show IC/ICA. Root on Capsicum and Lycianthes to match the other folders.

9 BUCKy
   A BUCKy .concordance file with sample-wide and genome-wide concordance factors and their 95%
   credibility intervals. Open or drop it; PieTree draws the primary concordance tree. The pies
   show the concordance factor, the most supported conflicting split and the rest. Then try:
   Above branch = "BUCKy CF with 95% credibility interval".

   Folders 6 to 9 come from the same simulation (400 gene trees), so you can open the tree from
   one folder and add the others with File > Import other support to compare the measures.

Things to try with any folder
   Select a tip and press Delete to remove it from the tree.
   Select a clade, press Label, and try the styles (bar, bracket, bar with end ticks, shaded band,
   text only), vertical text and bar thickness; drag the label sideways in the figure.
   Click the legend to rename slices or change colours, and drag it anywhere.
   Plot > gCF and sCF plot opens the plot in its own window; on the figure, drag the plot to move
   it and drag its bottom right corner to resize it.
   Export offers PDF, SVG, EPS, PNG, TIFF, JPEG and BMP with a 1 to 1000 dpi slider.

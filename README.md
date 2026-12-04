# PieTree

**Interactive desktop application for mapping concordance and conflict onto phylogenetic trees**

PieTree draws IQ-TREE concordance factors (gCF and sCF), PhyParts gene tree conflict (Smith et al. 2015), ASTRAL quartet support, Quartet Sampling scores, internode certainty and BUCKy concordance factors as pie charts on an editable phylogenetic tree, and exports publication-ready figures. You can reroot, rotate, collapse, prune, colour and label the tree with the pies staying on their branches, add Smith-style conflict charts and a gCF against sCF plot, and export vector PDF, SVG or EPS or high-resolution PNG, TIFF, JPEG or BMP.

PieTree does not depend on the organisms studied. It works for any multilocus dataset, whether plants, fungi, animals, algae or microbes, and whether the loci come from transcriptomes, target capture (for example Angiosperms353), ultraconserved elements, BUSCO genes or organelle genomes.

Version 0.4.0 (beta). Developed by the Museomics Research Group, Finnish Museum of Natural History (LUOMUS), University of Helsinki. Open source under the [MIT licence](LICENSE).

![An example PieTree figure](docs/example_figure.png)

*An example figure made with PieTree from simulated data (14 Solanaceae taxa, 600 gene trees). Each node has a gCF pie inside an sCF ring, the small labelled pies are the legend, and the gCF against sCF plot on the right is coloured by ultrafast bootstrap.*

## Download

Download the latest `pietree-0.4.0.zip` from the [Releases page](https://github.com/Pangolin69/PieTree/releases). The zip contains the Mac app, Windows and Linux launchers, the program as a single `pietree.jar`, and a **Test files** folder with example data for every feature.

## Contents

1. [Installing and starting](#1-installing-and-starting)
2. [Toolbar and menus](#2-toolbar-and-menus)
3. [Input files](#3-input-files)
4. [Pies](#4-pies)
5. [Branch labels](#5-branch-labels)
6. [Editing the tree](#6-editing-the-tree)
7. [Clade labels](#7-clade-labels)
8. [Legend](#8-legend)
9. [PhyParts conflict charts](#9-phyparts-conflict-charts)
10. [gCF and sCF plot](#10-gcf-and-scf-plot)
11. [Tree layout and tip labels](#11-tree-layout-and-tip-labels)
12. [Exporting and saving](#12-exporting-and-saving)
13. [Command line](#13-command-line)
14. [Keyboard and mouse](#14-keyboard-and-mouse)
15. [Troubleshooting and limits](#15-troubleshooting-and-limits)
16. [Licence and how to cite](#16-licence-and-how-to-cite)

## 1. Installing and starting

PieTree needs Java 21 or newer. If it is missing, install the free Temurin build from [adoptium.net](https://adoptium.net). Unzip the download anywhere; nothing else is installed.

**Mac.** Double-click **PieTree.app**. You can drag it to Applications and to the Dock, and drop tree or concordance files on its icon. The first time, macOS will probably block it; see the next section.

**Windows.** Double-click `Create desktop shortcut (Windows).vbs` once to put a PieTree shortcut with its icon on the desktop, or double-click `pietree-gui.bat`.

**Linux.** Run `bin/pietree`, or double-click `bin/pietree.jar`.

**First run.** Choose Help, Open example data to load a complete example with gCF, sCF and PhyParts results, or try the folders in **Test files**, whose README explains what each one shows.

### Security warnings on macOS and Windows

When you first open PieTree, macOS or Windows may warn that the app comes from an unidentified developer or that it was blocked to protect your computer. This does not mean anything harmful was found. Both systems show this warning for any program downloaded from the internet that has not been signed with a paid developer certificate, and PieTree is not signed yet. Download PieTree only from the [Releases page](https://github.com/Pangolin69/PieTree/releases). Each download only has to be unblocked once, using either the menus or the command line as described below.

**macOS, using the menus.** Double-click PieTree.app and close the warning. Open System Settings, choose Privacy & Security, scroll down to the Security section, and click **Open Anyway** next to the message about PieTree. Confirm with your password or Touch ID, then click **Open**. On macOS 14 Sonoma and earlier you can instead Control-click PieTree.app, choose **Open**, and confirm.

**macOS, using the command line.** Open Terminal and remove the quarantine flag that macOS adds to downloaded files. Type the command below with a space at the end, drag the unzipped PieTree folder into the Terminal window to fill in its path, and press Return.

```
xattr -dr com.apple.quarantine /path/to/pietree-0.4.0
```

To check that the flag is gone, run `xattr -lr /path/to/pietree-0.4.0`. The output should not mention `com.apple.quarantine`.

**Windows, using the menus.** The simplest way is to unblock the zip before you extract it. Right-click `pietree-0.4.0.zip`, choose **Properties**, tick **Unblock** at the bottom of the General tab, click **OK**, and then extract the zip. If you have already extracted it and the blue "Windows protected your PC" window appears, click **More info** and then **Run anyway**.

**Windows, using the command line.** Open PowerShell and unblock every file in the extracted folder, changing the path if you extracted it somewhere else.

```powershell
Get-ChildItem -Path "$env:USERPROFILE\Downloads\pietree-0.4.0" -Recurse | Unblock-File
```

You can also unblock the zip itself before extracting it.

```powershell
Unblock-File -Path "$env:USERPROFILE\Downloads\pietree-0.4.0.zip"
```

**Linux.** No warning is shown. If the launcher does not start, make it executable with `chmod +x bin/pietree`.

Please do not switch off Gatekeeper on macOS (for example with `spctl --master-disable`) or SmartScreen on Windows. Those settings protect your whole computer, and PieTree only needs the one-time unblocking described here. Signed and notarised releases are planned, and once they are available these warnings will no longer appear.

![PieTree when it opens](docs/screenshots/s01_start.png)

## 2. Toolbar and menus

The PieTree window has four parts. The toolbar runs across the top, the figure fills the centre as a white page, the side panel on the right holds the drawing settings, and the status bar at the bottom shows the last message, with a Log button for the full history of the session. The tables below list every toolbar button and menu.

![The PieTree window with the example data](docs/screenshots/s02_window.png)

| Toolbar button | What it does |
|---|---|
| PieTree logo | Opens the About window (version, licence, how to cite) |
| Open tree | Opens a Newick or NEXUS tree |
| IQ-TREE CF | Imports IQ-TREE `.cf.stat` tables |
| PhyParts | Imports PhyParts output |
| More support | Imports ASTRAL quartet support, Quartet Sampling, internode certainty or BUCKy output |
| Export | Opens the Export window |
| Plot | Opens the gCF and sCF plot window |
| Undo, Redo | Steps back or forward through edits (100 steps) |
| Root here | Places the root on the branch of the selected node |
| Rotate | Swaps the order of the selected node's clades |
| Ladderize | Sorts all clades by size |
| Collapse | Draws the selected clade as a triangle, or opens it again |
| Colour | Colours the branches of the selected clade |
| Shade | Shades the background of the selected clade |
| Label | Adds or edits a clade label |
| −, Fit, + | Zoom out, fit to the window width, zoom in |

| Menu | Contents |
|---|---|
| File | Open tree, Import IQ-TREE, Import PhyParts, Import other support (ASTRAL, Quartet Sampling, internode certainty, BUCKy), Export figure, Export gCF and sCF plot, Save tree as Newick, Save settings, Load settings, Close tree |
| Edit | Undo, Redo, Root here, Root on outgroup, Rotate, Ladderize (both directions), Collapse or expand, Colour branches, Shade clade, Label clade, Rename tip, Tip label colour, Delete, Remove all conflict charts, Clear formatting |
| Plot | gCF and sCF plot, Export gCF and sCF plot, Legend |
| View | Zoom in, Zoom out, Fit width |
| Help | Open example data, Input files, Show log, About PieTree |

## 3. Input files

You can open a tree first and then import concordance results onto it, or import the results alone and PieTree draws the tree that came with them. Files can also be dropped on the window or, on a Mac, on the app icon.

![The Input files help window](docs/screenshots/s03_input_help.png)

**Trees.** Newick and NEXUS, including IQ-TREE `.treefile` and `.contree`, RAxML, ASTRAL, BEAST and FigTree files. Quoted names, `[&key=value]` annotations and NEXUS translate tables are read. Internal node labels such as `85.2/100` are kept as support values. Trees without terminal branch lengths, as written by ASTRAL, are drawn with their tips run out to the right edge.

**IQ-TREE concordance factors.** Choose IQ-TREE CF and select `prefix.cf.stat` (several at once are allowed). The matching `prefix.cf.branch` must sit in the same folder, because it links each branch ID in the table to its branch. With IQ-TREE 3, gCF and sCF are usually computed in two runs, for example

```
iqtree3 -t species.treefile --gcf loci.treefile --prefix concord_gcf
iqtree3 -te species.treefile -p ALN_DIR --scfl 100 --prefix concord_scfl
```

Import both tables. PieTree joins them by bipartition, so different branch IDs in the two runs do not matter. The gCF pie shows gCF, gDF1, gDF2 and gDFP, and the sCF pie shows sCF, sDF1 and sDF2. Support values in the table's `Label` column are put back on the tree when it has none.

**PhyParts.** Run PhyParts with `-a 1`, choose PhyParts and select any of its output files. PieTree reads `prefix.concon.tre` (concordant and conflicting counts) and, if present, `prefix.hist` with `prefix.node.key` (the count of every alternative). It then asks for the number of gene trees you analysed. The pie has the four slices of Smith et al. (2015), namely concordant, top alternative, other conflict, and uninformative or missing.

**How values are matched.** Every value is stored by the taxa on each side of its branch, not by a node of a file. Pies therefore stay on their branches when you reroot, rotate or ladderize, and they move onto any other tree with the same taxa, for example an ASTRAL or dated tree opened after the import. PhyParts values are rooted clades, so root the species tree as the gene trees were rooted. Taxa and branches that cannot be matched are reported in the log.

### ASTRAL, Quartet Sampling, internode certainty and BUCKy

Besides IQ-TREE and PhyParts, PieTree reads four further summaries of gene tree discordance and draws each as a pie on every branch. Use **File, Import other support** or the **More support** button, or simply open or drop the files on the window, because PieTree recognises them.

![The Import other support menu](docs/screenshots/s21_import_menu.png)

| Program | File to choose | Pie slices | Branch labels |
|---|---|---|---|
| ASTRAL or ASTER | the tree written with `-t 2` (or `-t 8`) | q1, q2, q3: quartets supporting the main topology and its two alternatives | local posterior probability, or q1 (%) |
| Quartet Sampling | `RESULT.labeled.tre.figtree`, or `RESULT.node.scores.csv` with `RESULT.labeled.tre` (`RESULT.node.counts.csv` is used when present) | concordant, major discordant, minor discordant and uninformative quartets | QC/QD/QI, or QC |
| RAxML `-f i` or QuartetScores | `RAxML_IC_Score_BranchLabels.*`, or the QuartetScores tree | the branch against its most frequent conflicting bipartition, as implied by its IC | IC/ICA, or IC |
| BUCKy | the `.concordance` file | concordance factor, most supported conflicting split, the rest | CF, or CF with its 95% credibility interval |

Like the IQ-TREE values, these are stored by bipartition, so they stay on their branches when you reroot and can be combined with any other pie, for example an ASTRAL pie with a BUCKy ring. Quartet Sampling node labels (QS1, QS2 …) can be shown under **Node numbers**.

![ASTRAL quartet support](docs/screenshots/s17_astral.png)

*ASTRAL quartet support: q1 in blue, q2 and q3 in green and red, with the local posterior probability above each branch.*

![Quartet Sampling](docs/screenshots/s18_quartet_sampling.png)

*Quartet Sampling: concordant, major and minor discordant and uninformative quartets, with QC/QD/QI above each branch.*

![Internode certainty](docs/screenshots/s19_internode_certainty.png)

*Internode certainty from RAxML: IC/ICA above each branch.*

![BUCKy concordance factors](docs/screenshots/s20_bucky.png)

*BUCKy: the primary concordance tree with sample-wide concordance factors.*

The pie for internode certainty is derived from the IC score itself. IC = 1 − H(p), where H is the binary entropy and p is the frequency of the branch relative to its most frequent conflicting bipartition (Salichos and Rokas 2013), so each IC gives one p. For quartet-based IC scores from QuartetScores, the pie shows the share that the score implies, not a count.

## 4. Pies

Pies are set under **Pies** in the side panel. After an import PieTree picks sensible pies itself (gCF with an sCF ring when both are loaded), which you can change at any time.

![PhyParts pies inside gCF rings, sized by informative genes and numbered](docs/screenshots/s04_pies.png)

| Setting | Choices and effect |
|---|---|
| Pie | None, gCF (IQ-TREE), sCF (IQ-TREE), PhyParts, quartet support (ASTRAL), Quartet Sampling, internode certainty or BUCKy CF |
| Second pie | None or another summary, drawn with the first |
| Two pies as | Pie and outer ring, or two pies side by side (first on the node, second on its branch) |
| Radius (pt) | Pie size, 2 to 30 points |
| Outline, Outline width, Draw outline | Colour and thickness of the circle around each pie and ring, or no outline |
| Node numbers | None; 1, 2, 3 down the tree; PhyParts node IDs; IQ-TREE branch IDs; or Quartet Sampling node labels |
| Size pies by informative genes or sites | Pie area follows the number of informative gene trees, decisive gene trees or informative sites, as in Smith et al. (2015) |
| Slice colours | One colour button per slice for each shown summary, with Reset colours |

The default colours follow the PhyParts convention, with blue for concordant, green for the first or top alternative, red for the second alternative or other conflict, and grey for paraphyly, polyphyly or uninformative gene trees.

## 5. Branch labels

Under **Branch labels**, choose what is printed above and below each internal branch. A label is centred on the branch when it fits there; otherwise it ends just left of the pie on a white backing so it stays readable.

![Branch labels showing gCF counts above and sCF below](docs/screenshots/s05_branch_labels.png)

| Option | Shows |
|---|---|
| Support label | The whole node label, for example `85.2/100` |
| Support, first value | For example SH-aLRT |
| Support, second value | For example UFBoot |
| gCF (%) | Gene concordance factor |
| gCF count of decisive genes | For example `98/120` |
| sCF (%) | Site concordance factor |
| PhyParts concordant genes | Gene trees concordant with the clade |
| PhyParts conflicting genes | Gene trees in conflict with the clade |
| ASTRAL quartet support q1 (%) | Share of quartets supporting the branch |
| ASTRAL local posterior probability | Local PP of the branch |
| Quartet Sampling QC/QD/QI, or QC | Quartet Sampling scores |
| Internode certainty (IC), or IC/ICA | Internode certainty scores |
| BUCKy concordance factor, with or without its 95% credibility interval | BUCKy sample-wide CF |

Size and colour apply to all branch labels, and **Hide support below** hides support values under a threshold.

## 6. Editing the tree

Click a node, a branch or a tip label to select it. Most edits act on the selection and are in the toolbar, the Edit menu and the right-click menu. Every edit can be undone.

![The right-click menu on a node](docs/screenshots/s06_context_menu.png)

| Action | How | Notes |
|---|---|---|
| Root here | Toolbar, Edit menu, right-click | Branch lengths, support values and pies move with their branches |
| Root on outgroup | Edit menu | Type the outgroup taxa separated by commas |
| Rotate | Toolbar, right-click | Reverses the order of the node's clades |
| Ladderize | Toolbar, Edit menu | Sorts every clade by size, in either direction, or one clade only |
| Collapse or expand | Toolbar, right-click, double-click a node | Draws the clade as a labelled triangle |
| Colour branches | Toolbar, right-click | A colour set further down overrides it |
| Shade clade | Toolbar, right-click | Tinted box behind the clade and its tip labels |
| Rename tip | Right-click, double-click a tip | Changes only the shown name, so imports still match |
| Tip label colour, bold | Right-click, Edit menu | For one tip or every tip in a clade |
| Delete tip or clade | Right-click, Edit menu, Delete key | At least three tips must remain |
| Clear formatting | Right-click, Edit menu | For one clade or the whole tree |

After a deletion the remaining pies keep the values computed with all taxa; PieTree notes this in the log. To get values for the reduced taxon set, rerun the analysis without those taxa. **Save tree as Newick** writes the edited tree for use in other programs.

## 7. Clade labels

Select a clade and press **Label**, or click an existing clade label in the figure, to open the clade label editor. Changes show in the figure as you make them.

![The clade label editor](docs/screenshots/s07_clade_label.png)

| Setting | Choices |
|---|---|
| Text | Any text; leave empty to remove the label |
| Style | Bar, Bracket, Bar with end ticks, Shaded band, Text only |
| Colour | Any colour; by default the clade's branch colour |
| Bar thickness (pt) | 0.2 to 12 |
| Font size (pt) | 3 to 48 |
| Bold, Italic | Font style |
| Vertical text | Text runs down the side of the clade |

Drag a clade label sideways in the figure to move it, for example to stagger nested labels.

## 8. Legend

The legend explains the slices of every pie shown. Choose its look under **Tree, Legend** in the side panel.

![The legend editor](docs/screenshots/s08_legend.png)

| Legend | Looks like |
|---|---|
| Small labelled pie | One example pie per summary with a line from each slice to its name |
| Colour boxes | A coloured square and the full name of each slice |
| No legend | None |

Click the legend in the figure, or choose **Plot, Legend**, to rename any slice and change its colour for gCF, sCF and PhyParts. Drag the legend anywhere on the figure; **Put below the tree** brings it back.

## 9. PhyParts conflict charts

A conflict chart shows, for one node, how the conflicting gene trees are spread over alternative topologies, as in Figure 3 of Smith et al. (2015). Each alternative's share of the informative gene trees is plotted largest first on a log scale, with the chosen node in red and the other nodes in grey. A steep drop means one dominant alternative, which may point to a single competing history such as introgression; a long flat tail means conflict spread over many rare topologies, more typical of incomplete lineage sorting or gene tree error.

![Two PhyParts conflict charts linked to their nodes](docs/screenshots/s09_conflict_charts.png)

Right-click a node and choose **Add conflict chart** (offered when PhyParts output with `.hist` and `.node.key` was imported). Charts are stacked in the left margin close to their nodes, each joined to its pie by a line. Chart width, height and the grey context lines are set under **Conflict charts** in the side panel.

## 10. gCF and sCF plot

The plot shows gCF against sCF for every branch that has both, with a dashed line where they are equal, as in the IQ-TREE concordance tutorial. Each point is coloured by its branch support. Branches with high sCF but low gCF often indicate gene tree estimation error rather than real conflict; branches low on both deserve a closer look.

![The gCF and sCF plot window](docs/screenshots/s10_plot_window.png)

Open it with **Plot, gCF and sCF plot** or the Plot toolbar button.

| Setting | Choices |
|---|---|
| On the tree | Off; right of the tree; below the tree; where I drag it |
| Colour by | Bootstrap, UFBoot, SH-aLRT, posterior probability (PP), local PP (ASTRAL), aBayes, or any name you type |
| Value in label | Which part of a label such as `85.2/100` is used |
| Colours | Viridis, Magma, Cividis, Blues or Greys |
| Size, point radius, axis titles | Free to set |
| Number the points as the nodes | Labels each point with its node number |
| Grey panel, dashed diagonal | On or off |

On the figure, drag the plot to move it and drag its bottom right corner to resize it. **Export plot** saves the plot on its own.

## 11. Tree layout and tip labels

![A phylogram with aligned tip labels, a collapsed clade and a shaded, coloured clade](docs/screenshots/s11_layout.png)

| Section | Setting | Effect |
|---|---|---|
| Tree | Shape | Phylogram or cladogram |
| Tree | Width, tip spacing (mm) | Size of the tree; increase spacing when pies or labels crowd |
| Tree | Branch width, branch colour | Line thickness and default colour |
| Tree | Align tip labels | Lines up tip labels at the right with dotted guides |
| Tree | Scale bar | Substitutions per site under a phylogram |
| Tip labels | Font, size, italic | Helvetica, Arial, Times New Roman, Georgia and others |
| Tip labels | Show underscores as spaces | `Solanum_nigrum` is shown as *Solanum nigrum* |
| Clades | Label size, shading | Default clade label size and shading opacity |

The figure in the window is the figure that is exported. Zoom does not change the exported size.

## 12. Exporting and saving

**Export** opens the Export window. Choose the whole figure or the gCF and sCF plot on its own, the format and, for images, the resolution.

![The Export window](docs/screenshots/s12_export.png)

| Format | Kind | Notes |
|---|---|---|
| PDF | Vector | Editable text, standard Helvetica fonts |
| SVG | Vector | Editable in Illustrator, Inkscape or Affinity |
| EPS | Vector | Editable text |
| PNG | Image | Optional transparent background |
| TIFF (LZW) | Image | Lossless, optional transparent background |
| JPEG | Image | Quality 95% |
| BMP | Image | Uncompressed |

The resolution slider runs from 1 to 1000 dpi and starts at 300 dpi. The resolution is written into every image file, so layout programs place it at the intended size. **Save settings** writes every drawing setting to a text file and **Load settings** applies one, so a house style can be reused across figures or on the command line.

## 13. Command line

Everything the figure needs can be done without the window, for example on a computing cluster. Run `bin/pietree` (or `java -jar pietree.jar`). Without arguments it opens the window; `pietree --help` lists the options.

![The command line help and a plot run](docs/screenshots/s13_command_line.png)

```
pietree plot --iqtree concord_gcf.cf.stat --iqtree concord_scfl.cf.stat \
    --pie gcf --pie2 scf --outgroup Capsicum_annuum,Lycianthes_biflora \
    --ladderize down --scatter right --support-name UFBoot -o figure.pdf

pietree plot --tree species.treefile --phyparts out.concon.tre --genes 353 \
    --pie phyparts --style nodeNumbers=phyparts --charts 0,1,7 -o phyparts.tif --dpi 600
```

| Option | Meaning |
|---|---|
| `--tree FILE` | Newick or NEXUS tree to draw |
| `--iqtree FILE.cf.stat` | IQ-TREE table; repeat for a gCF run and an sCF run |
| `--phyparts FILE` | Any PhyParts output file or the `-o` prefix |
| `--genes N` | Number of gene trees given to PhyParts |
| `--astral FILE` | ASTRAL or ASTER tree written with `-t 2` |
| `--qs FILE` | Quartet Sampling `RESULT.labeled.tre.figtree` or `RESULT.node.scores.csv` |
| `--ic FILE` | `RAxML_IC_Score_BranchLabels.*` or a QuartetScores tree |
| `--bucky FILE` | BUCKy `.concordance` file |
| `--pie`, `--pie2` | `gcf`, `scf`, `phyparts`, `astral`, `qs`, `ic`, `bucky` or `none` |
| `--outgroup A,B,...` | Root on the clade of these taxa |
| `--ladderize up` or `down` | Order clades by size |
| `--cladogram` | Ignore branch lengths |
| `--charts all` or `ID,ID` | PhyParts conflict charts for these node IDs |
| `--scatter right` or `below` | Add the gCF and sCF plot to the figure |
| `--support-name NAME` | Colour key title of the plot |
| `--scatter-out FILE` | Also write the plot on its own |
| `--style KEY=VALUE` | Any drawing setting; repeat as needed |
| `--style-file FILE` | Settings saved from the window |
| `--dpi N` | Resolution of image formats, 1 to 1000 (default 600) |
| `-o FILE` | Figure to write; `.pdf`, `.svg`, `.eps`, `.png`, `.tif`, `.jpg` or `.bmp` |
| `--newick FILE` | Also write the edited tree |

## 14. Keyboard and mouse

Shortcuts use Cmd on a Mac and Ctrl on Windows and Linux.

![The Edit menu with its shortcuts](docs/screenshots/s14_edit_menu.png)

| Keys | Action |
|---|---|
| Cmd O | Open tree |
| Cmd I | Import IQ-TREE |
| Cmd Shift P | Import PhyParts |
| Cmd E | Export figure |
| Cmd S | Save tree as Newick |
| Cmd Z, Cmd Shift Z | Undo, Redo |
| Cmd R | Root here |
| Cmd T | Rotate |
| Cmd L | Ladderize |
| Cmd K | Collapse or expand |
| Delete or Backspace | Delete tip or clade |
| Cmd G | gCF and sCF plot window |
| Cmd =, Cmd −, Cmd 0 | Zoom in, zoom out, fit width |

| Mouse | Action |
|---|---|
| Click a node, branch or tip label | Select it |
| Double-click a tip | Rename it |
| Double-click a node | Collapse or expand the clade |
| Right-click (Ctrl-click on a Mac) | Clade and tip menu |
| Click a clade label, the legend or the plot | Open its editor |
| Drag the legend or the plot | Move it anywhere on the figure |
| Drag the plot's bottom right corner | Resize the plot |
| Ctrl or Cmd and mouse wheel | Zoom |

## 15. Troubleshooting and limits

The **Log** button in the status bar shows every message of the session, including unmatched taxa and branches.

![The PieTree log](docs/screenshots/s15_log.png)

| Problem | What to do |
|---|---|
| macOS or Windows says PieTree cannot be opened | See [Security warnings on macOS and Windows](#security-warnings-on-macos-and-windows) in section 1 |
| "PieTree needs Java 21 or newer" | Install Temurin 21 or later from adoptium.net |
| "Cannot find prefix.cf.branch" | Keep each `.cf.stat` beside its `.cf.branch` |
| Some branches have no pie | Those bipartitions are not in the tree on screen; the log lists them |
| PhyParts pies look wrong after rerooting | Root the species tree as the gene trees were rooted |
| The grey PhyParts slice is too large or too small | Give the true number of gene trees when importing |
| No Add conflict chart in the menu | Import PhyParts output that includes `.hist` and `.node.key` |
| The gCF and sCF plot is empty | Import both IQ-TREE tables |
| An ASTRAL tree gives no pies | Run ASTRAL with `-t 2` (or `-t 8`); `-t 3` and `-t 4` write posterior probabilities only |
| Pies or labels overlap | Increase tip spacing, reduce the pie radius or collapse clades |
| A journal wants embedded fonts | Export SVG and save it as PDF from Illustrator or Inkscape, or export TIFF |

PieTree draws what the source programs computed; it does not compute concordance or test hypotheses. The figure is a rectangular tree; circular and unrooted layouts are not available in this version.

## 16. Licence and how to cite

PieTree is open source under the [MIT licence](LICENSE), free to use, change and share as long as the copyright notice stays. It bundles FlatLaf (Apache License 2.0) and OpenPDF (LGPL 2.1 or MPL 2.0).

![The About window](docs/screenshots/s16_about.png)

Please cite PieTree as

> Poczai P (2027) PieTree: an interactive desktop application for mapping concordance and conflict onto phylogenetic trees. Journal of Molecular Evolution, submitted

Please also cite the programs that produced your data.

**Concordance factors**

Minh BQ, Hahn MW, Lanfear R (2020) New methods to calculate concordance factors for phylogenomic datasets. Molecular Biology and Evolution 37:2727–2733. https://doi.org/10.1093/molbev/msaa106

Mo YK, Lanfear R, Hahn MW, Minh BQ (2023) Updated site concordance factors minimize effects of homoplasy and taxon sampling. Bioinformatics 39:btac741. https://doi.org/10.1093/bioinformatics/btac741

**IQ-TREE 3**

Wong TKF, Ly-Trong N, Ren H, Demotte P, Baños H, Roger AJ, Susko E, Bielow C, De Maio N, Goldman N, Hahn MW, dos Reis M, Le VS, Huttley GA, Lanfear R, Minh BQ (2026) IQ-TREE 3: phylogenomic inference software using complex evolutionary models. Molecular Biology and Evolution 43:msag117. https://doi.org/10.1093/molbev/msag117

**PhyParts**

Smith SA, Moore MJ, Brown JW, Yang Y (2015) Analysis of phylogenomic datasets reveals conflict, concordance, and gene duplications with examples from animals and plants. BMC Evolutionary Biology 15:150. https://doi.org/10.1186/s12862-015-0423-0

**ASTRAL quartet support**

Sayyari E, Mirarab S (2016) Fast coalescent-based computation of local branch support from quartet frequencies. Molecular Biology and Evolution 33:1654–1668. https://doi.org/10.1093/molbev/msw079

**Quartet Sampling**

Pease JB, Brown JW, Walker JF, Hinchliff CE, Smith SA (2018) Quartet Sampling distinguishes lack of support from conflicting support in the green plant tree of life. American Journal of Botany 105:385–403. https://doi.org/10.1002/ajb2.1016

**Internode certainty**

Salichos L, Rokas A (2013) Inferring ancient divergences requires genes with strong phylogenetic signals. Nature 497:327–331. https://doi.org/10.1038/nature12130

Salichos L, Stamatakis A, Rokas A (2014) Novel information theory-based measures for quantifying incongruence among phylogenetic trees. Molecular Biology and Evolution 31:1261–1271. https://doi.org/10.1093/molbev/msu061

**BUCKy**

Ané C, Larget B, Baum DA, Smith SD, Rokas A (2007) Bayesian estimation of concordance among gene trees. Molecular Biology and Evolution 24:412–426. https://doi.org/10.1093/molbev/msl170

Larget BR, Kotha SK, Dewey CN, Ané C (2010) BUCKy: gene tree/species tree reconciliation with Bayesian concordance analysis. Bioinformatics 26:2910–2911. https://doi.org/10.1093/bioinformatics/btq539

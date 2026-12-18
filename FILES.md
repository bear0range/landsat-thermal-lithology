# Files and conventions

The 26 files in `companion/` match the uncompressed contents of `Survey_companion.zip`. Row counts exclude CSV headers. The root script [table6.py](table6.py) reads these files without changing them.

| File | CSV rows | Contents |
| --- | ---: | --- |
| [acquisition.csv](companion/acquisition.csv) | 60 | Component weights and weighted pair masses for the observed fit. |
| [balance.csv](companion/balance.csv) | 2 | Total variation before and after matching the thermal bins. |
| [check.py](companion/check.py) | — | Checks file digests, synthetic results and aggregate calculations. |
| [checksums.txt](companion/checksums.txt) | — | SHA-256 for the other 25 files in this directory. |
| [controlled_tables.csv](companion/controlled_tables.csv) | 26 | Audit inventory of the controlled outputs. Some outputs require restricted inputs. |
| [controlled_verification.md](companion/controlled_verification.md) | — | Methods and results from the authors’ controlled replay. |
| [Data_and_Code_Availability.md](companion/Data_and_Code_Availability.md) | — | Source providers, attribution and conditions of access. |
| [distance.csv](companion/distance.csv) | 4 | Perturbation distances for original and common recipient sets. |
| [E2.csv](companion/E2.csv) | 204 | Country estimates by learner, factor and component omission. |
| [E2_windows.csv](companion/E2_windows.csv) | 12,264 | Remapped window contributions by class pair and model setting. |
| [environment.txt](companion/environment.txt) | — | Software versions for the controlled analysis. |
| [expected.json](companion/expected.json) | — | Twelve reference quantities from the five-site example. |
| [fig7.csv](companion/fig7.csv) | 4 | Score changes for the examples in Figure 7. |
| [fig7_inputs.csv](companion/fig7_inputs.csv) | 16 | Class probabilities for the recorded and swapped examples in Figure 7. |
| [input_manifest.csv](companion/input_manifest.csv) | 26 | Digests of controlled inputs before remapping. These cover a different set of files from checksums.txt. |
| [optical.csv](companion/optical.csv) | 6 | Weighted results under optical grouping. |
| [optical_window.csv](companion/optical_window.csv) | 438 | Window contributions to the optical grouping results. |
| [overlap.csv](companion/overlap.csv) | 144 | Pairwise list intersections, target counts and Jaccard similarity. |
| [paired.csv](companion/paired.csv) | 612 | Paired differences for the full sample and component omissions. |
| [paired_histogram.csv](companion/paired_histogram.csv) | 19,919 | Integer differences in hits and draw frequencies. |
| [paired_summary.csv](companion/paired_summary.csv) | 72 | Full-sample contrasts with matched omission bounds. |
| [README.md](companion/README.md) | — | Commands, field definitions and links between analyses and tables. |
| [replay.csv](companion/replay.csv) | 144 | Full-sample survey results and bounds across omissions. |
| [thermal_bins.csv](companion/thermal_bins.csv) | 37 | Thermal distance distributions before and after matching. |
| [visits.csv](companion/visits.csv) | 1,224 | Survey summaries by allocation rule, including omissions. |
| [window.py](companion/window.py) | — | Enumeration of all 120 thermal assignments for five synthetic sites. |

## Reading survey rows

Select `country=AU`, `learner=GB`, `target=S`, `pct=10` in [replay.csv](companion/replay.csv). The two rows describe the same budget under different rules. Use `removed=all` in files that include omissions. Retain matching keys for both rules when examining any one omission.

- AU and BR denote Australia and Brazil. GB, RF and XGB denote LightGBM, random forest and XGBoost.
- I, M and S denote igneous, metamorphic and sedimentary rocks. In filenames such as E2, the letter is part of the analysis name.
- F uses optical measurements and R uses thermal measurements. FR combines both at each site. D replaces the thermal measurements with window averages.
- B counts visits. The model columns count hits. The random column gives the expected hits under random selection. The perm column gives the mean hits for the fixed FR model after thermal reassignment.
- Gain equals FR minus perm. In paired tables P denotes the pooled gain and Q the quota gain. Compute gap as P minus Q. Divide by B and multiply by 100 for percentage points.
- In the paired histogram, delta is the paired difference in one draw and count is its frequency. The sum of counts is the number of draws.
- In the overlap table, FR_D_n counts sites selected by both models. FR_D_target counts the shared target sites. FR_D_J equals FR_D_n divided by twice B minus FR_D_n.
- In the score tables, Q denotes a score component. See the [original table guide](companion/README.md#table-guide) for aggregation weights and the distinction between rows for all pairs and rows for individual class combinations.

The controlled audit records refer to files and programs that require additional access. A digest in the controlled input manifest is a provenance record. To check the files distributed here, run `python -I companion/check.py` with the complete companion directory.

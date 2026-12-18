# Landsat thermal radiance and lithological survey selection

Which outcrops should a team revisit if it can return to only one site in ten? In the Australian example, two classifiers each identified 556 sedimentary sites in a list of 774 visits. Only 443 sites appeared on both lists. One classifier used the thermal radiance recorded at each site. The other used averages within each geographic window.

This repository accompanies *Does the spatial assignment of Landsat thermal radiance matter for lithology classification and survey selection?* It provides a five-site synthetic experiment and checks on summary data from retrospective surveys in Australia and Brazil.

## Run the checks

Use CPython 3.9 or later with assertions enabled. Python 3.12 is the tested series. All three scripts use the standard library and run offline. From the root of this repository, run these commands in a terminal.

```sh
python -I companion/window.py
python -I companion/check.py
python -I table6.py
```

On Windows, `py -3` can replace `python` if the Python launcher is installed. On macOS and Linux, use `python3` if needed. Keep the files in their original locations. The packages in `companion/environment.txt` describe the separate analysis that used station records.

1. **Synthetic example.** [window.py](companion/window.py) enumerates all 120 assignments of five thermal inputs. Compare the 12 outputs with [expected.json](companion/expected.json).
2. **Verification.** [check.py](companion/check.py) reads the [checksum manifest](companion/checksums.txt), repeats the synthetic calculation and checks the supplied tables. The final line should be `PASS`. A checksum error can arise from re-saving a CSV in a spreadsheet or changing its line endings. Start again with an unmodified copy.
3. **Worked example.** [table6.py](table6.py) reconstructs the eight rows of Table 6, then calculates the paired difference and its Monte Carlo standard error from the frequency counts in [paired_histogram.csv](companion/paired_histogram.csv). The script checks those results against the reported summaries.

If you downloaded **Survey_companion.zip** separately, extract it to an empty directory. Run `python -I window.py` and `python -I check.py` from that directory. The 26 files correspond exactly to [companion/](companion/). The repository adds the Table 6 script and documentation.

## Read the Australian example

LightGBM was trained on twelve lithological subclasses. The table shows the sedimentary target at a budget of 774 visits. In each draw, the two thermal observations for each site move together within the same window. The fitted model stays fixed. Both selection rules use the same draw.

| Allocation of visits | Hits with recorded assignment | Mean hits after reassignment | Difference in hits |
| --- | ---: | ---: | ---: |
| One ranking across all sites | 556 | 528.53 | +27.47 |
| Proportional quotas by window | 471 | 477.85 | −6.85 |

The paired difference is **34.33 hits** across 1,024 draws, or **4.44 percentage points** of precision. The calculation uses the unrounded gains. The estimated quota effect changed sign when groups of shared satellite passes were omitted. At a 5% budget, both estimates were positive. The result depends on the budget and allocation rule.

## Find the evidence

| Question | Files and manuscript location |
| --- | --- |
| How many sites did the models identify? | [replay.csv](companion/replay.csv) and [visits.csv](companion/visits.csv), Table 6 and Notes S12, S17–S18 |
| How much do model selections overlap? | [overlap.csv](companion/overlap.csv), Table S22c |
| How does allocation affect the paired estimates? | [paired.csv](companion/paired.csv), [paired_summary.csv](companion/paired_summary.csv) and [paired_histogram.csv](companion/paired_histogram.csv), Tables S22a–b |
| What changes in the pairwise scores? | [fig7_inputs.csv](companion/fig7_inputs.csv), [fig7.csv](companion/fig7.csv), [E2.csv](companion/E2.csv) and [E2_windows.csv](companion/E2_windows.csv), Figure 7 and Note S19 |
| How were further controls checked? | [Table guide](companion/README.md#table-guide) and [file inventory](FILES.md), Notes S21–S22 |

## Scope and access

These checks cover arithmetic on the supplied summaries and the synthetic experiment. Rebuilding site lists from individual observations, retraining the classifiers and regenerating the original permutations require additional controlled inputs. See [data sources and access conditions](companion/Data_and_Code_Availability.md) and the [record of the controlled analysis](companion/controlled_verification.md). Requests for controlled verification may be directed to the corresponding author through the journal, subject to the source terms.

## Citation and reuse

Xu, Y. Landsat thermal radiance and lithological survey selection (verification software and aggregate data). Version 1.0.1. [GitHub release v1.0.1](https://github.com/bear0range/landsat-thermal-lithology/releases/tag/v1.0.1).

For an archived copy, cite the DOI of the version you used if available. The [citation metadata](CITATION.cff) identifies the software release.

The MIT License applies to the Python scripts. CC BY 4.0 applies to the author’s original documentation and aggregate tables to the extent that the author holds the relevant rights. Third-party materials remain subject to their own terms.

See [rights and attribution](RIGHTS.md) for the scope of reuse. The original data providers retain their respective rights.

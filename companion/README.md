# Thermal assignment and survey selection

Extract this archive to an empty directory. Run the following commands there with CPython 3.9 or later, with assertions enabled. Only the standard library is needed. Tested with Python 3.12.14. No downloads or credentials are required.

```text
python -I window.py
python -I check.py
```

The first command enumerates 120 assignments at five synthetic sites, checks identities and emits the 12 quantities in expected.json rounded to ten decimal places. The second verifies SHA-256 checksums, runs that example again, checks the binary transposition result for sample sizes 2–8 and tests the aggregate files. Numerical comparisons use an absolute tolerance of 1e-10 unless otherwise specified in code. The last line should read PASS. If a checksum fails, unpack the original files again without changing line endings. Keep the complete folder together.

## Table guide

* Main Table 6 and Tables S12, S17 and S18 use replay.csv. Select GB for the 48 LightGBM rows. All three learners have the same 48 tasks. F uses optical observations, R thermal observations, FR both and D window means in place of site radiance. I, M and S denote igneous, metamorphic and sedimentary rock. B counts visits. The column random is the expected number of random hits. The column perm is the mean number after thermal reassignment. Gain equals FR minus perm. Jaccard refers to the original and reassigned lists from the same model.
* Tables S22a–b use paired_summary.csv. For every country, learner, component omission, target and budget, join the two rules in visits.csv. The file paired.csv reports 612 paired comparisons. In paired_histogram.csv each integer delta is the pooled gain minus the quota gain in one draw. Frequency weights recover the paired mean and standard error without access to candidate identities. Multiply by 100/B for precision differences in percentage points. The string all in removed retains all sites. Recompute deletion limits from matched omissions, never from separate marginal limits. Component ranges refer to observed scenes only.
* Table S22c uses overlap.csv. Its intersections compare two original models. The suffixes n, target and J denote common visits, common hits and Jaccard similarity.
* Table S19 uses E2_windows.csv and E2.csv. Window keys have been remapped within country. Use comb=all for totals. IM, IS and MS are components of the unlike-label analysis, not additional windows. Use factor=1 for the unchanged model. The weight column averages windows within states and then states. Recompute these weights on the retained windows for each omission. Divide total opposite mass by total unMass before converting to percent. For the aggregate sign comparison, sum cellOpp across class pairs with the same window weights. The component masses in acquisition.csv already include weights. Figure 7 and Table S19d use fig7_inputs.csv and fig7.csv. Probabilities follow I, M, S, with the recipient first and the donor second.
* Table S22d uses optical_window.csv and optical.csv. These comparisons allow self-assignment. Tables S21a and S22e use distance.csv, balance.csv and thermal_bins.csv. The latter retains the original bin width. R and C in the bin file index the two donor pools. Reported mass is normalized separately in each pool.
* See controlled_verification.md for the real-data run, input_manifest.csv for hashes of its immediate inputs and Data_and_Code_Availability.md for the conditions of access. The file environment.txt describes the controlled analysis environment. Those packages are unnecessary for these two commands.

The aggregate checks reproduce arithmetic on the supplied summaries. Reconstructing the original sites, fitted classifiers and permutations requires controlled access. These are retrospective comparisons at recorded sites.

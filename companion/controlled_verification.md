# Controlled verification record

This record distinguishes checks made from the retained inputs from checks that a reader can run on aggregate files. A fresh local extraction was used for the controlled replay. This was a computational rerun by the study team. No independent human replication or new field verification is claimed.

## Inputs and replay

The controlled driver replicate.py verified SHA-256 digests of 74 dependencies. Software versions are in environment.txt. The result inventory in controlled_tables.csv lists the outputs checked against the stored estimates. The driver used a relative and an absolute tolerance of 1e-10 for numerical comparisons. All 26 tables passed. Station files, model artifacts, sources linking component codes to observations and draw-level records remain in the controlled archive.

1. patches18.py reconstructed 54 features from retained arrays and validity masks for 5,521 training sites, 7,744 Australian evaluation sites and 7,446 Brazilian evaluation sites. The maximum absolute difference was 8.89e-16 or less.
2. gate.py checked site order, class order, the original predictions and crossed arrays. Across four fits and both countries the 584 window checks covered 60,760 diagonal rows and a sample of 18,412 off-diagonal predictions. These are model evaluations, not counts of distinct sites. Ordering is recipient, thermal donor, parent class. See S13 for tolerances.
3. lists.py used country seeds 18014 and 18015. Each draw reassigns the thermal inputs and recomputes both rankings on the same candidate set. scores18.py and controls.py reconstructed contributions and control analyses. confirm.py checked the linked records. Analysis of the archived draws repeated the rankings and unrounded summaries, checked observed ties, reconstructed paired contrasts and rebuilt the component ranges. Draw counts are recorded per row in visits.csv.
4. The secondary aggregation script analysis19.py used the original inputs and then the freshly extracted version. All 16 published analysis CSV files were byte-identical between these runs. Of the 26 immediate file hashes in input_manifest.csv only the hash of K0.csv differed. Its floating-point audit residuals varied by at most 2.23e-16. The row keys, axis hashes, dimensions and checked counts agreed. Hashes refer to the original inputs, before the window identifiers were remapped. Do not compare them to checksums of the distributed summaries.
5. The unrounded pooled and quota gains in the main Australian example were 27.47265625 and −6.8544921875 hits. The paired gap was 34.3271484375 hits. Subtracting printed means can differ in the last decimal. The paired Monte Carlo standard error was 0.27958944 hits. This measures numerical precision for the fixed observations.

## Access

See Data_and_Code_Availability.md. A controlled review should use a fresh extraction and run the driver before the secondary analysis. For a discrepancy, check the ordered station keys and class order, tensor axes and identity prediction, quota rounding, tie order and the exact random stream before comparing printed numbers. The archive supplied here checks de-identified summaries and the synthetic example without redistributing individual source records.

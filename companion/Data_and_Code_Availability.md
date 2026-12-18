# Data and code availability

The analysis uses [Landsat Collection 2 Level 2](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2), Australian state geological records and [Brazilian Geological Survey outcrop and rock records](https://geoportal.sgb.gov.br/server/rest/services/geologia/afloramentos/MapServer/layers). Supplementary Notes S1–S4 give provider links, recording conventions, processing and attribution. Note S20 lists the counts from the historical candidate archive. The [USGS Level 2 product guide](https://www.usgs.gov/media/files/landsat-8-9-collection-2-level-2-science-product-guide) documents the thermal product.

A standalone five-site synthetic example, expected output and aggregate tables accompany the manuscript. They contain no survey coordinates. The station-level material, acquisition links, derived features, classifiers and crossed probabilities are retained locally. A reviewer may request a supervised run or restricted access through the corresponding author, subject to each source's terms. No public repository deposit or unrestricted licence is asserted. For a supervised check, verify the dependency hashes, run the supplied replay in a fresh directory and compare the exported summaries with the supplied numerical targets. Share aggregate residuals only if permitted.

| Source | Records and conditions | Material for review |
|---|---|---|
| SA | [SARIG](https://map.sarig.sa.gov.au/), Department for Energy and Mining, Government of South Australia. Keep the source credit in S1. | Candidate and scene counts, controlled join |
| WA | [WAROX](https://dasc.dmirs.wa.gov.au/home?productAlias=WAROX+Lithology), State of Western Australia. Retain the departmental attribution. | Three batches, controlled station key |
| TAS | [Mineral Resources Tasmania](https://www.mrt.tas.gov.au/products/digital_data/data_downloads/samples_and_observations_data), CC BY 3.0 AU as recorded in S1 | Attributed source and retained counts |
| QLD | [Field sites](https://spatial-gis.information.qld.gov.au/arcgis/rest/services/GeoscientificInformation/GeologyObservations/MapServer/0), State of Queensland. Provider attribution in S1. | Controlled feature link |
| VIC | [Rock sites](https://discover.data.vic.gov.au/dataset/rock-site-locations), [outcrops](https://discover.data.vic.gov.au/dataset/geological-outcrops), CC BY 4.0 as recorded in S1 | Linked flags and grouped results |
| NSW | [Field observations](https://geonetwork.geoscience.nsw.gov.au/geonetwork/srv/api/records/01e1cb3e67fe0e428f9daec0cd2b45a218a69ae9), Geological Survey of NSW | Field descriptions, controlled screen |
| Brazil | Geological Survey of Brazil, provider link above | Controlled multilingual records and derived labels |
| Imagery | USGS Landsat Collection 2. Preserve identifiers, dates and provider credits. | Retained arrays and validity masks |

Where no redistribution licence is specified here, use the provider endpoint or the controlled procedure. Author review of source rights was supplied separately. This document does not confer rights over the combined data.

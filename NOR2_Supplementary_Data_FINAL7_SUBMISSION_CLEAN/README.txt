Supplementary Data for
"Path-State-Dependent Aging-Direction Sensitivity in CMOS NOR2 Chains"
M. Sun, J. Sun, and T. Wang

This archive contains the machine-readable data underlying the data-bearing figures and tables of the manuscript and its Supplementary Material. DATA_INDEX.csv lists each supplied file, the manuscript or Supplementary item it supports, its dimensions, and its SHA-256 hash. COLUMN_DICTIONARY.csv defines the supplied columns and maps them to the notation used in the manuscript.

Two acquisition domains are kept separate and must not be joined on corner labels alone:
(i) the 2-ns-dwell main direction map, and
(ii) the 8-ns-dwell transfer campaign.

The stack-position-exchange source is a separate paired acquisition: both original-position and swapped-position members are re-acquired under the same conditioned input history. Its original-position values must therefore not be substituted with records from the 2-ns main direction map.

Classification labels follow the precision-aware rule of Section II. Undefined reversal intervals remain blank. Values associated with Supplementary Table S11 retain their published six-decimal precision.

Simulation netlists, analysis scripts, and hash manifests are available from the corresponding author upon reasonable request.


All files are frozen at the values used for the manuscript figures and tables; DATA_INDEX.csv lists each file with its SHA-256 hash. Three acquisition domains are kept separate: the 2-ns first-cycle main map, the conditioned second-cycle stack-exchange pairs (20-ns window), and the 8-ns transfer campaign. B denotes reporting precision, not solver uncertainty.

The 2-ns primary first-cycle domain, conditioned second-cycle domain (20 ns stop), and 8-ns transfer domain are distinct. B describes report precision, not solver uncertainty. Raw solver signs and precision-aware categories are not interchangeable. Fig.1(b) contains numerical cumulative-delay data; Fig.1(a)/(c) are topology/definition diagrams.
The fresh ratio uses the reported numerator, with source-precision numerator/ratio stored separately. The 0.7922% maximum applies only to the 135 nMOS-dominant tPHL records, not all 700 rows and not a settling test.
Actual scientific CSV count: 41; archive member count (including index, dictionary and README): 44.

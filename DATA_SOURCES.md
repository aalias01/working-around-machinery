# Data sources and terms

## OSHA Severe Injury Reports

- Provider: Occupational Safety and Health Administration, U.S. Department of Labor.
- [Dataset and dashboard](https://www.osha.gov/severe-injury-reports).
- [Original release ZIP](https://www.osha.gov/sites/default/files/January2015toNovember2025.zip), downloaded November 1, 2026.
- Release coverage: January 2015 through November 2025.
- Original ZIP SHA-256: `a3f7f434e200fb956131f12277378e592993a25db3f328716fbece106f846bb0`.
- Original CSV SHA-256: `406ffe7bc0758a447ad1650171b9c3f6990f901e8b73f167dad7cf60a97f13cd`.
- [DOL website-use policy](https://beta.dol.gov/about/notices/website-content-and-publication-practices): information created by DOL is generally public domain unless otherwise noted. Third-party material may carry separate restrictions. No Creative Commons license is assigned here to the entire source dataset.
- [OSHA methodology and limitations](https://www.osha.gov/sites/default/files/2024_Annual_Report_of_Fed_OSHA_SIRs.pdf#page=10).

The local raw release is preserved without modification. The included study input, `data/input/manufacturing_2024.csv`, contains all 2,853 records whose incident dates fall in 2024 and whose primary NAICS code begins with 31, 32, or 33. Its columns retain the incident identifiers, narratives, classifications, and outcomes needed for this study. Employer names, street addresses, geographic coordinates, and inspection identifiers are not included in the study input because this analysis does not use them. The subset is not guaranteed anonymous: the public original remains searchable.

The notebooks run from this complete 2,853-report study cohort. The original file had 105,996 records. [The extraction script](scripts/prepare_cohort.py) records how the subset was built, and the [source audit](data/processed/source_audit.json) records the source-file counts and checksums.

The derived input [reviewed_annotations.csv](data/input/reviewed_annotations.csv) contains the saved labels for the 150 sampled reports, including eligibility, task, interaction, and documentation fields. It identifies the ten reports used in the coached pilot. Both notebooks regenerate the sample and check the report IDs and search groups against this annotation file. [The annotation guide](analysis/annotation_guide.md) explains the fields and the rules used during review.

## Reproducing the analysis

The notebooks were run with Python 3.11 and the versions in [requirements.txt](requirements.txt). In a Python 3.11 environment, install the file with `python -m pip install -r requirements.txt`. Open JupyterLab from the project folder with `python -m jupyterlab` and run all cells in the [main notebook](notebooks/01_manufacturing_injuries.ipynb). The saved tables are embedded in the notebook. Running the notebook regenerates the sampling diagram and both findings figures in `figures/`. The [annotation-preparation notebook](notebooks/00_annotation_preparation.ipynb) runs separately on the same inputs and shows how the review worksheet was prepared before analysis.

To check the original extraction, download the ZIP linked above, verify its SHA-256, and run `python scripts/prepare_cohort.py --source /path/to/January2015toNovember2025.zip`. The script regenerates the cohort CSV and source audit. The included annotations are the saved review decisions used by the notebooks.

## Interpretation

The records are employer-reported severe incidents processed by OSHA. Federal jurisdiction, reporting thresholds, underreporting, and the administrative narrative limit coverage. They do not represent all U.S. workers. A report can involve multiple workers or outcomes; counts of reports are not necessarily counts of distinct injured people. No mention of a safeguard does not establish that the safeguard was absent. There are no task exposure denominators for comparing risk.

## Background references

- Yamin, S. C., Bejan, A., Parker, D. L., Xi, M., and Brosseau, L. M. (2016). *Analysis of workers' compensation claims data for machine-related injuries in metal fabrication businesses*. American Journal of Industrial Medicine, 59(8), 656–664. [PubMed](https://pubmed.ncbi.nlm.nih.gov/27195962/), [free full text at CDC Stacks](https://stacks.cdc.gov/view/cdc/202914).
- OSHA. *2022–2023 Severe Injury Report*, food-processing machinery spotlight. [Report](https://www.osha.gov/sites/default/files/OSHA_SIR_Annual_Report-2022-2023_final.pdf#page=10).
- Muller et al. (2019). *How Data Science Workers Work with Data: Discovery, Capture, Curation, Design, Creation*. [Paper](https://doi.org/10.1145/3290605.3300356).
- OSHA. [Severe injury reporting guidance](https://www.osha.gov/report).

These references inform the task-based reading of the incident narratives and the design of the annotation fields.

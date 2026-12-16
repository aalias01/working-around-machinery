# Working Around Machinery

What happened when a worker reached into a machine to clean it or clear a jam? I read OSHA severe injury reports to see which injury patterns recurred and what the reports could tell me about the conditions workers faced.

**[Read the final report (PDF)](notebooks/01_manufacturing_injuries.pdf)** · [Open the executed report notebook](notebooks/01_manufacturing_injuries.ipynb)

The report notebook contains the written study, analysis code, and saved result tables and figures.

## Abstract

I screened 2,853 OSHA manufacturing reports from 2024 and reviewed a random sample of 120 flagged and 30 unflagged reports. I coded the task, injury mechanism, and whether the report described machine motion, energy isolation, and guarding. Among 98 eligible flagged reports, 61 described a worker being caught, pulled in, or crushed. This was the most common mechanism group in all three tasks. Energy isolation went unmentioned in 91 reports, guarding in 82, and motion in 57. The unflagged audit found two relevant reports the search missed. The results can help frame questions about where workers need access and what needs to be documented during a safety review. The records lack exposure data for comparing injury risk across tasks.

## Supporting files

| What to find | Files |
| --- | --- |
| How I prepared and reviewed the 150-report worksheet | [Preparation notebook](notebooks/00_annotation_preparation.ipynb) · [Preparation PDF](notebooks/00_annotation_preparation.pdf) · [Annotation guide](analysis/annotation_guide.md) |
| Inputs for both notebooks | [2024 study cohort (2,853 reports)](data/input/manufacturing_2024.csv) · [Reviewed annotations (150 reports)](data/input/reviewed_annotations.csv) |
| Figures from the report | [Sampling flow](figures/sampling_flow.png) · [Injury interactions by task](figures/interaction_by_task.png) · [Equipment details documented in the reports](figures/documentation_completeness.png) |
| How I turned narrative details into labels | [Three examples (report PDF, page 13)](notebooks/01_manufacturing_injuries.pdf#page=13) |
| How I extracted the study cohort | [Extraction script](scripts/prepare_cohort.py) · [Source audit](data/processed/source_audit.json) |
| How I selected reports for review | [Screening rule](analysis/screening_rule.json) · [Sampling code](scripts/sampling.py) |
| How to rerun the analysis | [Reproduction instructions](DATA_SOURCES.md#reproducing-the-analysis) · [Python dependencies](requirements.txt) |

Both notebooks run from the included cohort and annotations.

## Sources and terms

- [Data documentation and reproduction notes](DATA_SOURCES.md) · [OSHA source dataset](https://www.osha.gov/severe-injury-reports) · [Department of Labor data-use terms](https://beta.dol.gov/about/notices/website-content-and-publication-practices)
- [Yamin et al. on machine-related injury claims](https://pubmed.ncbi.nlm.nih.gov/27195962/) · [Muller et al. on data work](https://doi.org/10.1145/3290605.3300356) · [OSHA’s machinery spotlight](https://www.osha.gov/sites/default/files/OSHA_SIR_Annual_Report-2022-2023_final.pdf#page=10) · [OSHA’s data limitations](https://www.osha.gov/sites/default/files/2024_Annual_Report_of_Fed_OSHA_SIRs.pdf#page=10)

Python, Jupyter, pandas, and Matplotlib.

[GitHub](https://github.com/aalias01)

© Alvin Alias

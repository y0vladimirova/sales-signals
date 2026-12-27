# Sales Signals
### From public job ads to an employer watchlist

> Final exam project — Data Science (SoftUni)  
> Category — *Working with data and text* + *Exploratory analysis and hypothesis testing*

---

## 1. Problem statement

A sales enablement vendor wants to find employers that may have a reason to review their sales processes or training. One clue is a company advertising many sales roles. But an employer that published 30 sales ads out of 40 is in a different position from an employer that published 30 out of 300. Weekly totals also depend on how much of the job market the archive captured.

The project asks **which employers show enough sales recruiting activity to warrant a review, and how does their share of sales ads change from week to week?** It builds a watchlist from public job ads and uses an independent occupational taxonomy to help decide which titles count as sales roles.

## 2. Objectives

| # | Objective | Main method |
| --- | --- | --- |
| 1 | Understand what the sources cover | Schema checks, unique IDs and weekly coverage counts |
| 2 | Identify sales roles from job titles | Text normalisation, O*NET title matching and keyword rules |
| 3 | Track employers week by week | Counts, proportions and percentage-point changes |
| 4 | Rank signals for manual review | A 1–10 priority score and evidence-based confidence tiers |
| 5 | Test for a change in recruiting mix | Matched employer weeks, paired sign test and sensitivity analysis |
| 6 | Make the results easy to inspect | Charts and three linked tables named Sales Signals, Job Posts and Sales Signal History |

## 3. Scope

- **In scope** — Ads first listed from 1 to 21 April 2024, grouped into three Monday–Sunday weeks. The sales definition focuses on non-retail sales representatives, sales engineers and sales managers.
- **Future work** — A longer observation window, verified executive appointments and validation against hiring or sales outcomes.

## 4. Assumptions

- One unique posting ID counts as one observed ad. An ad can represent several vacancies, and similar ads can be reposted.
- The company ID identifies the posting account, which may be an employer, a staffing firm or a job board.
- A sales share requires at least one captured ad for the employer that week. A week with no captured employer ads is marked as missing.
- The confidence tiers will describe the evidence behind the signal. Their thresholds are chosen for the review workflow.

## 5. Existing approaches

A simple watchlist could flag every employer with at least 30 sales ads. That is easy to explain, but larger accounts and weeks with heavier collection can dominate the list. Ranking by sales share alone creates a different problem. A company with one sales ad and one total ad would rank at 100%.

This project will show **counts and shares together**, compare an employer with its own prior week when there is enough coverage, and keep the original titles available for manual review.

## 6. Repository structure

| Path | Purpose |
| --- | --- |
| `README.md` | Project overview and setup |
| `main.ipynb` | Research question, methods, Python code and results |
| `data/postings_apr_2024.csv.gz` | Compact extract of observed job ads |
| `data/onet_titles_28_3.csv.gz` | Alternate titles and occupational labels |
| `prepare_data.py` | Rebuilds the compact extracts from the source ZIP files |
| `requirements.txt` | Python dependencies |

## 7. Setup

From the repository folder, install the dependencies and open the notebook.

```bash
python -m pip install -r requirements.txt
python -m jupyterlab main.ipynb
```

In VS Code, open `main.ipynb`, select the Python environment where you installed the dependencies, and choose **Run All**. Both data extracts are included.

## 8. Data

- **LinkedIn Job Postings (2023–2024), version 13.** The extract keeps the job ID, company ID, company name, title and original posting date for the study window. The original timestamp was converted to a UTC date. The extract contains **122,015 job ads**, of which **120,305** have a company ID. [Postings ZIP](https://www.kaggle.com/api/v1/datasets/download/arshkon/linkedin-job-postings/postings.csv?datasetVersionNumber=13)
- **O*NET® 28.3 Database.** The extract joins alternate titles to their occupation labels so a job title can be checked against an occupation code. [Text ZIP](https://www.onetcenter.org/dl_files/database/db_28_3_text.zip)

To rebuild the extracts, pass the two downloaded archives to `python prepare_data.py <postings.zip> <onet.zip>`.

## 9. Roadmap

- [x] Define the research question, load both sources and audit weekly coverage
- [ ] Prepare employer IDs and job titles for analysis
- [ ] Classify sales titles with O*NET and a text rule
- [ ] Build Job Posts and Sales Signal History
- [ ] Define the Sales Signals score and confidence tiers
- [ ] Visualise archive coverage and employer histories
- [ ] Test for a paired change in the share of sales ads
- [ ] Check whether a stricter title definition changes the results
- [ ] Export the tables and write the findings and limitations
- [ ] Verify the notebook from a fresh clone and complete the self-assessment

## 10. References

1. Arsh Koneru and collaborator, *LinkedIn Job Postings (2023–2024)*, version 13. [Kaggle dataset](https://doi.org/10.34740/KAGGLE/DSV/9200871)
2. U.S. Department of Labor, Employment and Training Administration, _O*NET 28.3 Database and Data Dictionary_. [Data dictionary](https://www.onetcenter.org/dl_files/database/db_28_3_dictionary.pdf)

## Self-assessment

**First chapter.** Both datasets load and the posting IDs are unique. The final study week contains about 69% of all ads in the extract. That uneven coverage is the main challenge identified so far and motivates comparing sales-ad shares alongside raw counts.

## Data licenses

The adapted jobs extract is shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The adapted O*NET extract is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [O*NET database terms](https://www.onetcenter.org/license_db.html)

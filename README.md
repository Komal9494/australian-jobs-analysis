# Data Analyst Job Market Analysis

An exploratory data analysis project examining 2,253 Data Analyst job listings sourced from Glassdoor. Built using Python to clean, analyse, and visualise hiring trends, salary benchmarks, in-demand skills, and geographic distribution across the US job market.

## Dashboard Preview

![Dashboard](output/dashboard_charts.png)

## Project Structure

```
australian-jobs-analysis/
├── data/
│   └── DataAnalyst.csv          # Source dataset (Glassdoor via Kaggle)
├── scripts/
│   └── analysis.py              # Full analysis and chart generation
├── output/
│   ├── dashboard_charts.png     # 6-chart dashboard (saved PNG)
│   ├── industry_job_counts.csv  # Jobs by industry
│   ├── salary_by_seniority.csv  # Avg salary by seniority level
│   ├── state_job_counts.csv     # Jobs by US state
│   └── skills_in_demand.csv     # Skill mention counts
└── README.md
```

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.9 | Core analysis language |
| pandas | Data cleaning and transformation |
| matplotlib | Chart layout and rendering |
| seaborn | Statistical visualisations |
| CSV / Kaggle | Data source |

## Key Findings

### Top Industries Hiring Data Analysts
IT Services (324 listings) and Staffing & Outsourcing (320) dominate hiring, followed by Health Care Services & Hospitals (151) and Computer Hardware & Software (111).

### Salary by Seniority Level
| Level | Avg Salary (USD) |
|---|---|
| Manager / Director | $78K |
| Senior | $75K |
| Mid-Level | $72K |
| Junior | $64K |

### Most In-Demand Skills
SQL leads at 62% of job listings, closely followed by Excel (61%). Python appears in 29% of listings and Tableau in 28% — confirming SQL and Excel remain the core baseline while Python and Tableau are strong differentiators.

| Skill | Mentions |
|---|---|
| SQL | 1,177 |
| Excel | 1,146 |
| Python | 548 |
| Tableau | 534 |
| R | 384 |
| AWS | 237 |
| Power BI | 154 |
| Machine Learning | 154 |

### Top States for Data Analyst Jobs
California leads with 518 listings, followed by Texas (340) and New York (282).

### Salary by Company Size
Smaller companies (1–50 employees) offer slightly higher average salaries ($74.7K) compared to large enterprises (10,000+ employees, $69.6K) — suggesting compensation is competitive at startups and boutique firms.

### Top Sectors by Average Salary
Real Estate ($85K) and Biotech & Pharmaceuticals ($83K) offer the highest average salaries for Data Analysts, ahead of the broader Information Technology sector ($74K).

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR-USERNAME/australian-jobs-analysis.git
cd australian-jobs-analysis
```

### 2. Install dependencies
```bash
pip3 install pandas matplotlib seaborn openpyxl
```

### 3. Add the dataset
Download `DataAnalyst.csv` from [Kaggle](https://www.kaggle.com/datasets/andrewmvd/data-analyst-jobs) and place it in the `data/` folder.

### 4. Run the analysis
```bash
python3 scripts/analysis.py
```

Output files will be saved to the `output/` folder automatically.

## Dataset
## Live Dashboard

View the interactive Tableau Public dashboard here:
[Data Analyst Job Market Analysis — Tableau Public](https://public.tableau.com/views/DataAnalystJobMarketAnalysis_17812668687240/DataAnalystJobMarketAnalysis2253GlassdoorListings)

Source: [Data Analyst Jobs — Glassdoor (Kaggle)](https://www.kaggle.com/datasets/andrewmvd/data-analyst-jobs)
Records: 2,253 job listings
Fields: Job Title, Salary Estimate, Job Description, Rating, Company Name, Location, Industry, Sector, Company Size, Revenue

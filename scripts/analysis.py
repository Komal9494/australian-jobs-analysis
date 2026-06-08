# ─────────────────────────────────────────────────────────────
# Data Analyst Job Market Analysis
# Author : Komal Tayade
# Dataset: Data Analyst Jobs — Glassdoor (Kaggle, 2253 records)
# Output : 4 CSV files + 1 PNG chart saved to output/
# ─────────────────────────────────────────────────────────────

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs('output', exist_ok=True)

# ── 1. LOAD ───────────────────────────────────────────────────
df = pd.read_csv('data/DataAnalyst.csv')
print(f"Loaded {df.shape[0]} rows, {df.shape[1]} columns")

# ── 2. CLEAN ──────────────────────────────────────────────────
df = df.drop_duplicates()

df['Min Salary'] = df['Salary Estimate'].str.extract(r'\$(\d+)K').astype(float)
df['Max Salary'] = df['Salary Estimate'].str.extract(r'-\$(\d+)K').astype(float)
df['Avg Salary'] = (df['Min Salary'] + df['Max Salary']) / 2

df = df.dropna(subset=['Avg Salary'])
df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')

df = df[df['Industry'] != '-1']
df = df[df['Sector']   != '-1']
df = df[df['Size']     != '-1']
df = df[df['Size']     != 'Unknown']

print(f"After cleaning: {df.shape[0]} rows remain")

# ── 3. SENIORITY ──────────────────────────────────────────────
def get_seniority(title):
    title = str(title).lower()
    if any(w in title for w in ['senior', 'sr.', 'sr ', 'lead', 'principal']):
        return 'Senior'
    elif any(w in title for w in ['junior', 'jr', 'entry', 'associate']):
        return 'Junior'
    elif any(w in title for w in ['manager', 'director', 'head', 'vp', 'chief']):
        return 'Manager / Director'
    else:
        return 'Mid-Level'

df['Seniority'] = df['Job Title'].apply(get_seniority)
df['State'] = df['Location'].str.extract(r',\s*([A-Z]{2})$')

# ── 4. ANALYSES ───────────────────────────────────────────────
industry_counts = df['Industry'].value_counts().head(10).reset_index()
industry_counts.columns = ['Industry', 'Job Count']

salary_by_level = (df.groupby('Seniority')['Avg Salary']
                   .mean().round(1).reset_index()
                   .sort_values('Avg Salary', ascending=False))

state_counts = df['State'].value_counts().head(10).reset_index()
state_counts.columns = ['State', 'Job Count']

skills = ['Python', 'SQL', r'\bR\b', 'Excel', 'Tableau',
          'Power BI', 'Spark', 'AWS', 'Azure', 'Machine Learning']
skills_df = pd.DataFrame([
    {'Skill': s, 'Mentions': df['Job Description'].str.contains(s, case=False, na=False).sum()}
    for s in skills
]).sort_values('Mentions', ascending=False)

size_order = ['1 to 50 employees', '51 to 200 employees',
              '201 to 500 employees', '501 to 1000 employees',
              '1001 to 5000 employees', '5001 to 10000 employees',
              '10000+ employees']
salary_by_size = (df[df['Size'].isin(size_order)]
                  .groupby('Size')['Avg Salary'].mean().round(1)
                  .reindex(size_order).reset_index())
salary_by_size.columns = ['Company Size', 'Avg Salary']

salary_by_sector = (df.groupby('Sector')['Avg Salary'].mean().round(1)
                    .sort_values(ascending=False).head(5).reset_index())
salary_by_sector.columns = ['Sector', 'Avg Salary']

# ── 5. SAVE CSVs ──────────────────────────────────────────────
industry_counts.to_csv('output/industry_job_counts.csv', index=False)
salary_by_level.to_csv('output/salary_by_seniority.csv', index=False)
state_counts.to_csv('output/state_job_counts.csv',       index=False)
skills_df.to_csv('output/skills_in_demand.csv',          index=False)

print("\n--- KEY FINDINGS ---")
print("\nTop 5 Industries:\n",   industry_counts.head())
print("\nSalary by Seniority:\n", salary_by_level)
print("\nTop 5 States:\n",        state_counts.head())
print("\nTop Skills:\n",           skills_df)

# ── 6. CHARTS ─────────────────────────────────────────────────
sns.set_theme(style='whitegrid')
fig, axes = plt.subplots(2, 3, figsize=(20, 12))
fig.suptitle('Data Analyst Job Market Analysis — 2253 Glassdoor Listings',
             fontsize=15, fontweight='bold')

def hbar(data, x, y, ax, color, title, xlabel):
    sns.barplot(data=data, x=x, y=y, hue=y, ax=ax,
                palette=color, legend=False)
    ax.set_title(title); ax.set_xlabel(xlabel); ax.set_ylabel('')

def vbar(data, x, y, ax, color, title, ylabel):
    sns.barplot(data=data, x=x, y=y, hue=x, ax=ax,
                palette=color, legend=False)
    ax.set_title(title); ax.set_ylabel(ylabel); ax.set_xlabel('')
    for p in ax.patches:
        ax.annotate(f"${p.get_height():.0f}K",
                    (p.get_x() + p.get_width()/2, p.get_height()),
                    ha='center', va='bottom', fontsize=9)

hbar(industry_counts, 'Job Count', 'Industry', axes[0,0],
     'Blues_r', 'Top 10 Industries Hiring Data Analysts', 'Number of Job Listings')

vbar(salary_by_level, 'Seniority', 'Avg Salary', axes[0,1],
     'Greens_r', 'Average Salary by Seniority Level (USD $K)', 'Avg Salary ($K)')

hbar(state_counts, 'Job Count', 'State', axes[0,2],
     'Oranges_r', 'Top 10 US States for Data Analyst Jobs', 'Number of Job Listings')

hbar(skills_df, 'Mentions', 'Skill', axes[1,0],
     'Purples_r', 'Most In-Demand Skills (Job Description Mentions)', 'Mentions')

hbar(salary_by_size, 'Avg Salary', 'Company Size', axes[1,1],
     'Reds_r', 'Average Salary by Company Size (USD $K)', 'Avg Salary ($K)')

hbar(salary_by_sector, 'Avg Salary', 'Sector', axes[1,2],
     'YlOrBr_r', 'Top 5 Sectors by Average Salary (USD $K)', 'Avg Salary ($K)')

plt.tight_layout()
plt.savefig('output/dashboard_charts.png', dpi=150, bbox_inches='tight')
print("\nChart saved → output/dashboard_charts.png")
print("CSVs saved  → output/")
plt.show()

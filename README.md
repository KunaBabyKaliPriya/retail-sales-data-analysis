# Retail Sales — Data Cleaning & Visualization Project

A complete, reproducible **Data Analyst** project: it takes a raw, messy
retail sales CSV, cleans it, runs exploratory data analysis (EDA), produces
publication-quality charts + a one-page executive dashboard, and writes a
full markdown report with insights and recommendations.

> **Author:** Data Analyst Intern  
> **Stack:** Python 3.9+, Pandas, NumPy, Matplotlib, Seaborn

---

## 📁 Project Structure

```
data_analysis_project/
├── README.md                  ← you are here (how to install & run)
├── REPORT.md                  ← final project report (insights & conclusion)
├── code/
│   ├── generate_dataset.py    ← creates the raw "dirty" dataset
│   └── analysis.py            ← cleaning + EDA + visualizations + report
├── data/
│   ├── raw_sales.csv          ← raw input (with missing / duplicates / outliers)
│   ├── clean_sales.csv        ← cleaned output
│   └── summary_statistics.csv ← describe() output
└── visualizations/
    ├── 00_dashboard.png       ← executive one-pager
    ├── 01_bar_sales_by_category.png
    ├── 02_hist_sales_distribution.png
    ├── 03_box_profit_by_category.png
    ├── 04_heatmap_correlation.png
    ├── 05_scatter_discount_vs_profit.png
    ├── 06_pie_segment_share.png
    ├── 07_trend_monthly_sales.png
    └── 08_region_sales_vs_profit.png
```

---

## ✅ Prerequisites

You only need **Python 3.9 or newer**. Check with:

```bash
python --version
# or
python3 --version
```

If Python isn't installed:
- **Windows / macOS:** download from <https://www.python.org/downloads/>
- **Linux (Debian/Ubuntu):** `sudo apt install python3 python3-pip python3-venv`
- **macOS (Homebrew):** `brew install python`

---

## ⚙️ Installation (one-time setup)

### 1. Unzip the project
```bash
unzip data_analysis_project.zip
cd data_analysis_project
```

### 2. (Recommended) Create a virtual environment
```bash
# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate

# Windows (PowerShell)
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install the required Python libraries
```bash
pip install --upgrade pip
pip install pandas numpy matplotlib seaborn
```

(Or, in one line: `pip install pandas numpy matplotlib seaborn`)

---

## ▶️ How to Run

You can run the project in **two ways**.

### Option A — Run the full analysis on the included dataset (default)
The cleaned data and all charts are already included, but you can regenerate
everything from scratch:

```bash
python code/analysis.py
```

This will:
1. Load `data/raw_sales.csv`
2. Clean it (missing values, duplicates, outliers, dtypes, column names)
3. Run EDA & summary statistics
4. Save 9 charts into `visualizations/`
5. Write `data/clean_sales.csv` and `REPORT.md`

Expected runtime: **under 30 seconds**.

### Option B — Regenerate the raw dataset too
The raw CSV is synthetic and seeded, so you can rebuild it as well:

```bash
python code/generate_dataset.py   # rewrites data/raw_sales.csv
python code/analysis.py           # then runs the full pipeline
```

---

## 📊 What You'll Get

After running, open these files:

| File | What it shows |
|------|---------------|
| `REPORT.md` | Full written report — objective, cleaning steps, EDA, insights, recommendations, conclusion |
| `visualizations/00_dashboard.png` | One-page executive dashboard (best place to start) |
| `visualizations/01–08_*.png` | Individual professional charts (bar, hist, box, heatmap, scatter, pie, trend, region) |
| `data/clean_sales.csv` | Analysis-ready cleaned dataset |
| `data/summary_statistics.csv` | `df.describe()` output for every column |

---

## 🧠 Project Workflow (what the code does)

```
raw_sales.csv
      │
      ▼
┌──────────────────────┐
│ 1. Data Cleaning     │  • snake_case column names
│    (Pandas)          │  • parse "$120" strings → float
│                      │  • drop 36 duplicate rows
│                      │  • impute missing region / profit / age
│                      │  • cap sales outliers via 3×IQR rule
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ 2. EDA               │  • overview & summary stats
│    (Pandas)          │  • correlation matrix
│                      │  • trend & distribution analysis
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ 3. Visualization     │  • Matplotlib + Seaborn
│                      │  • 8 individual charts
│                      │  • 1 dashboard composite
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ 4. Reporting         │  • Markdown report
│                      │  • Insights & recommendations
└──────────────────────┘
```

---

## 🛠️ Troubleshooting

| Problem | Fix |
|---------|-----|
| `python: command not found` | Use `python3` instead, or install Python from python.org |
| `ModuleNotFoundError: No module named 'seaborn'` | Run `pip install pandas numpy matplotlib seaborn` (make sure your virtual env is activated) |
| `pip` is missing | `python -m ensurepip --upgrade` then retry |
| Charts not appearing | They are saved to `visualizations/` as PNG files — open them from there |
| Permission denied writing files | Run the script from inside the project folder, not from a read-only location |

---

## 📦 Dependencies

| Library | Purpose | Tested version |
|---------|---------|----------------|
| pandas | Data loading & cleaning | ≥ 2.0 |
| numpy | Numerical operations | ≥ 1.24 |
| matplotlib | Plotting backend | ≥ 3.7 |
| seaborn | Statistical visualizations | ≥ 0.13 |

Install all of them at once:
```bash
pip install pandas numpy matplotlib seaborn
```

---

## 📜 License

educational project. Free to reuse, modify, and submit as part of
an internship or coursework portfolio.

# AI-Ready Dataset • Machine Learning Preprocessing • Population-Weighted Analysis
## 🧬 NHANES Cholesterol Distribution Analysis (2021–2022)
This repository provides a fully reproducible Python workflow for generating a machine-learning-ready dataset and visual analytics of total cholesterol levels among U.S. males aged 40–60, using the NHANES 2021–2022 cycle.

The project focuses on:

Creating a clean, structured dataset suitable for AI/ML models

Applying NHANES sampling weights for population-level accuracy

Performing statistical preprocessing

Producing high-quality visualizations for exploratory data analysis

Exporting a CSV file optimized for predictive modeling

This repository is ideal for data scientists, ML engineers, health-AI researchers, and public-health analysts working with clinical or epidemiological datasets.

## Project Highlights

✔ Converts raw NHANES .XPT files into structured ML-ready data
✔ Filters only 2021–2022 (SDDSRVYR = 12) to avoid contamination from newer cycles
✔ Correctly applies WTPH2YR survey weights
✔ Generates population-representative cholesterol distributions
✔ Uses 5 mg/dL bins (50–400 mg/dL) for optimized numerical ML input
✔ Produces analytics-ready files for AI models (regression, clustering, risk scoring, etc.)
✔ Includes a high-quality matplotlib visualization
✔ Outputs a CSV ready for ML pipelines, dashboards, or EDA notebooks

## 📊 Output Files
Machine-Learning-Ready Dataset
cholesterol_distribution_males_40_60_2021_2022.csv


## Columns included:

Column	Description
cholesterol_level	Numeric bin start values (50→400, step 5)
population_perc	Weighted percentage of population in that bin

This format is intentionally structured for:

Feature engineering

Predictive modeling

Risk stratification models

Statistical distribution modeling

Multi-class or regression-based classifiers

## AI & Machine Learning Use Cases

This dataset and workflow can be used for:

### 🔹 1. Statistical Modeling

Distribution fitting

Quantile estimation

Confidence interval analysis

### 🔹 2. Machine Learning

Cardiovascular risk prediction

Density-estimation models

Clustering cholesterol profiles

Training regression models

### 🔹 3. AI for Health Analytics

Population-level health modeling

Synthetic patient generation

Data augmentation for clinical models

### 🔹 4. Visualization & Dashboards

Plotly dashboards

BI tools (Power BI, Tableau)

Clinical dashboards and reporting

## 🛠 Technologies & Libraries

Python

Pandas — data cleaning & manipulation

NumPy — numerical/ML preprocessing

PyReadStat — load .XPT NHANES files

Matplotlib — high-quality charts

NHANES datasets (CDC)

## 📁 Repository Structure
/
├── cholesterol_analysis.py       # main processing script
├── DEMO_L.XPT                    # NHANES demographics (provided by user)
├── TCHOL_L.XPT                   # NHANES lab data (provided by user)
├── cholesterol_distribution_males_40_60_2021_2022.csv
└── README.md

##  How to Run the Project
1. Install required libraries
pip install pandas numpy pyreadstat matplotlib

2. Place NHANES XPT files in the project folder

Required files:

DEMO_L.XPT
TCHOL_L.XPT

3. Run the analysis
python cholesterol_analysis.py

4. View or download the output
cholesterol_distribution_males_40_60_2021_2022.csv

## 📈 Visualization

The script generates a bar-chart showing the weighted cholesterol distribution with:

A clean, professional matplotlib style

A highlighted reference point at 184 mg/dL

Gridlines for improved interpretability

Clear axes for publication or EDA

## Perfect for:

Jupyter Notebooks

Research papers

Presentations

Health dashboards

## 🔍 Why This Project Is Valuable

This project solves several common problems in health data science:

✔ Correct use of NHANES sampling weights
✔ Automated cleaning and preprocessing
✔ AI-ready dataset generation
✔ Reproducible, documented pipeline
✔ High-quality visuals for interpretation

Researchers often struggle with NHANES preprocessing — this repository provides a clean, correct, and ML-oriented template.

## 📄 License

Released under the MIT License
Free to use, modify, and integrate into private or commercial AI pipelines.

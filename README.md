# 📊 Data Analytics Projects

A collection of data analytics and visualization projects built with Python, pandas, NumPy, and Streamlit — exploring real-world (and realistic synthetic) datasets across finance, weather, and beyond.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![pandas](https://img.shields.io/badge/pandas-DataFrames-150458)
![NumPy](https://img.shields.io/badge/NumPy-Analysis-013243)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboards-red)
![Altair](https://img.shields.io/badge/Altair-Visualization-4C78A8)

## 📌 About

This repo is where I collect my data analytics projects as I build them — each one takes a raw or messy dataset, cleans and analyzes it with pandas/NumPy, and turns the results into an interactive dashboard rather than a static notebook. The goal is to get comfortable with the full pipeline: ingesting real data, handling its quirks, extracting genuine insights, and presenting them clearly.

Every project lives in its own folder with its own README, so this top-level file is just an index and quick overview.

## 🗂️ Projects

| Project | Description | Stack |
|---|---|---|
| [Expense Insight](./expense-insight) | Personal finance dashboard — auto-categorizes transactions, flags anomalies, tracks spending trends | pandas, NumPy, Streamlit |
| [Weather Analysis](./weather-analysis) | Explore and compare climate data (temperature, rainfall, AQI) across Indian states | pandas, NumPy, Altair, Streamlit |
| [F1 Stat Analyzer](./f1-stat-analyzer) | Race and season analytics — lap times, tire strategy, driver comparisons, and trend-based finishing position projections | pandas, NumPy, FastF1, Altair, Streamlit |
| *More coming soon* | | |

## 🛠️ Common Stack

- **pandas** — data cleaning, aggregation, transformation
- **NumPy** — statistical analysis, anomaly detection, trend-based projections
- **Matplotlib / Altair** — custom visualizations
- **Streamlit** — interactive dashboards
- **Domain-specific APIs** — e.g. FastF1 for live/historical F1 telemetry data

## 🚀 Running a Project

Each project folder is self-contained. From inside a project's folder:

```bash
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

## 📁 Repo Structure

```
data-analytics-projects/
├── expense-insight/
│   ├── app.py
│   ├── data/
│   └── README.md
├── weather-analysis/
│   ├── app.py
│   ├── data/
│   └── README.md
├── f1-stat-analyzer/
│   ├── app.py
│   ├── f1_cache/
│   └── README.md
└── README.md          ← you are here
```

## 👤 Author

**Surx** — Computer Science & IoT student, Pune, India
GitHub: [github.com/devsurx](https://github.com/devsurx)

## 📄 License

Open source under the [MIT License](LICENSE).
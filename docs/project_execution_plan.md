# Project Execution Plan & Course-Aligned Tech Stack

## 1. Activity Flow
1. **Data Ingestion:** Simulate high-frequency urban bus GPS coordinates, passenger counts, and traffic levels.
2. **Data Cleaning:** Remove invalid sensor readings (negative speeds, missing coordinates) and standardize timestamps.
3. **Storage & Batch Processing:** Store structured records in CSV/Parquet format and aggregate route-level metrics.
4. **EDA & Analytics Engine:** Analyze peak congestion hours and build a regression-based ETA estimator.
5. **Visualization:** Present fleet KPIs, route bottlenecks, and live ETA predictions on a dashboard.

## 2. Tools & Technologies (Aligned with Course Chapters)
- **Data Ingestion & Simulation:** Python (`pandas`, `numpy`)
- **Data Cleaning & Preprocessing:** Python (`pandas`)
- **Exploratory Data Analysis (EDA):** Jupyter Notebook (`matplotlib`, `seaborn`)
- **Analytics & ETA Modeling:** Python (`scikit-learn` Linear Regression)
- **Visualization Dashboard:** Streamlit / Power BI
- **Version Control & Collaboration:** GitHub & Microsoft Teams

## 3. Timeline (Gantt Overview)
- **Week 1 (Completed):** Problem statement, Teams & GitHub setup, initial blueprint.
- **Current Sprint (Target: 70% by Wednesday):** Data generation script, data cleaning pipeline, EDA notebook, and ETA prediction model.
- **Final Sprint (Remaining 30%):** Interactive dashboard UI, infrastructure cost estimates, and final report review.

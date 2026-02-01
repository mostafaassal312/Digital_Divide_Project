# 🎓 Digital Divide & E-Learning Impact Analytics
### Bridging the Gap: Analyzing SDG 4 (Quality Education) & SDG 10 (Reduced Inequalities)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Pipeline](https://img.shields.io/badge/Pipeline-ETL-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Project Overview
This project simulates and analyzes the impact of the **Digital Divide** on educational outcomes in **Lebanon**. By synthesizing data for 1,500 students across varying socio-economic backgrounds, we quantify how access to technology (Laptops, Internet, Electricity) correlates with academic performance.

**Key Goals:**
* **SDG 4 (Quality Education):** Measuring learning outcomes in crisis contexts.
* **SDG 10 (Reduced Inequalities):** Highlighting the disparity based on infrastructure.

## 🚀 Key Features (The Pipeline)
This project implements a full **ETL (Extract, Transform, Load)** pipeline:
1.  **Data Engineering:** Generates synthetic raw data simulating real-world bias (`data/raw`).
2.  **Data Processing:** Cleans missing values and transforms data (`data/raw/processed`).
3.  **Machine Learning:** Trains a Linear Regression model to predict student grades based on tech access.
4.  **Visualization:** Interactive Streamlit Dashboard for data storytelling.

## 📊 Insights & Results
* **Electricity Impact:** Every additional hour of electricity correlates with a **~0.5 point increase** in final grades.
* **The "Device Gap":** Students with no devices score significantly lower than those with laptops.
* **Model Accuracy:** The predictive model explains a significant portion of grade variance based solely on infrastructure variables.

## 📂 Project Structure
```text
Digital_Divide_Project/
├── data/
│   ├── raw/                  # Raw synthetic data (immutable)
│   └── raw/processed/        # Cleaned data ready for analysis
├── notebooks/                # Jupyter Notebooks for experiments
├── reports/
│   ├── figures/              # Auto-generated plots (PNG)
│   └── final_report.pdf      # Executive summary
├── src/
│   ├── data_engine.py        # Data generation logic
│   ├── model_engine.py       # ML training logic
│   ├── visualizer.py         # Plotting functions
│   └── dashboard.py          # Streamlit app
├── main.py                   # Master Pipeline Script
└── README.md                 # Documentation
```
# 🛠️ How to Run
This project uses a master pipeline script to automate the entire workflow.

* Install Dependencies:

Bash
```text
pip install pandas numpy seaborn plotly streamlit scikit-learn
```

* Run the Pipeline:

Bash
```text
python main.py
```
This command will generate data, clean it, train the model, save figures, and launch the dashboard automatically.

---
<br>
<div align="center">
  <p><b>Created by Mostafa El Assal</b></p>
  <p>📊 Full Stack Data Analyst | 🐍 Python Developer</p>
  <p><i>"Transforming Raw Data into Actionable Insights"</i></p>
  <br>
  <p>&copy; 2026 All Rights Reserved</p>
</div># Digital_Divide_Project

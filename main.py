# Path: main.py
import sys
import subprocess
import time
import os
import pandas as pd

# Import our custom engines
from src.data_engine import generate_lebanon_student_data
from src.visualizer import plot_grade_distribution, plot_internet_impact, save_plot
from src.model_engine import train_and_evaluate

def run_pipeline():
    print("="*50)
    print(">>> STARTING DIGITAL DIVIDE ANALYTICS PIPELINE")
    print("="*50)

    # --- STEP 1: Data Generation (Raw) ---
    print("\n[Step 1] Generating Fresh Synthetic Data...")
    raw_path = 'data/raw/digital_divide_v2.csv'
    
    # Generate raw data
    df_raw = generate_lebanon_student_data(num_students=1500, output_path=raw_path)
    time.sleep(1)

    # --- STEP 2: Data Processing (Clean & Save) ---
    print("\n[Step 2] Cleaning & Processing Data...")
    
    # 1. Take a copy to avoid modifying the raw data directly
    df_clean = df_raw.copy()
    
    # 2. Handle Missing Values (Transformation)
    # Fill NaN values in 'Device_Type' with 'No Device'
    df_clean['Device_Type'] = df_clean['Device_Type'].fillna('No Device')
    
    # 3. Save to Processed Folder
    processed_path = 'data/raw/processed/digital_divide_cleaned.csv'
    
    # Ensure the directory exists
    os.makedirs(os.path.dirname(processed_path), exist_ok=True)
    
    # Save the cleaned file
    df_clean.to_csv(processed_path, index=False)
    print(f"[SUCCESS] Cleaned data saved to: {processed_path}")
    time.sleep(1)

    # --- STEP 3: Visualization (Using Cleaned Data) ---
    print("\n[Step 3] Generating Reports & Figures...")
    
    # We use df_clean now instead of df_raw for accurate plotting
    fig1 = plot_grade_distribution(df_clean)
    save_plot(fig1, 'grade_distribution.png')
    
    fig2 = plot_internet_impact(df_clean)
    save_plot(fig2, 'internet_impact.png')
    
    print("[SUCCESS] All figures saved to reports/figures/")
    time.sleep(1)

    # --- STEP 4: Machine Learning (Using Cleaned Data) ---
    print("\n[Step 4] Training Predictive Model...")
    
    # The model is now trained on the clean data directly
    score, _ = train_and_evaluate(df_clean)
    
    print(f"[RESULT] Pipeline Result: Model Accuracy is {score*100:.2f}%")
    time.sleep(1)

    # --- STEP 5: Launch Dashboard ---
    print("\n[Step 5] Launching Interactive Dashboard...")
    print("Opening browser in 3 seconds...")
    time.sleep(2)
    
    # Launch Streamlit via subprocess
    subprocess.run([sys.executable, "-m", "streamlit", "run", "src/dashboard.py"])

if __name__ == "__main__":
    run_pipeline()
import pandas as pd
import numpy as np
import os

def generate_lebanon_student_data(num_students=1000, output_path='data/raw/digital_divide_v1.csv'):
    """
    Generates synthetic data simulating student reality under the Digital Divide (SDG 10) 
    and its impact on Education Quality (SDG 4).
    """
    
    # 1. Setup lists and probabilities
    # ---------------------------------------------------------
    locations = ['Urban (Beirut)', 'Rural (Akkar/Bekaa)', 'Refugee Camp']
    
    data = []

    # Removed emoji to prevent UnicodeError on Windows
    print(f"[INFO] Starting generation for {num_students} students...")

    for i in range(num_students):
        student_id = 20260001 + i
        
        # Location distribution: 50% Urban, 30% Rural, 20% Camps
        location = np.random.choice(locations, p=[0.5, 0.3, 0.2])
        
        # 2. Define Technology Access based on Location (SDG 10 Factors)
        # ---------------------------------------------------------
        if location == 'Urban (Beirut)':
            # Urban: Better odds for Laptops and Fiber internet
            device = np.random.choice(['Laptop', 'Tablet', 'Smartphone'], p=[0.6, 0.25, 0.15])
            internet = np.random.choice(['Fiber/DSL', '4G', '3G/Spotty'], p=[0.7, 0.2, 0.1])
            electricity = np.random.randint(12, 24) 
            
        elif location == 'Rural (Akkar/Bekaa)':
            # Rural: Higher reliance on Mobile Data (4G)
            device = np.random.choice(['Laptop', 'Smartphone', 'Shared Device'], p=[0.2, 0.5, 0.3])
            internet = np.random.choice(['4G', '3G/Spotty', 'No Internet'], p=[0.3, 0.6, 0.1])
            electricity = np.random.randint(6, 14) 
            
        else: # Refugee Camp
            # Camps: Severe technological disadvantage
            device = np.random.choice(['Smartphone', 'Shared Device', 'None'], p=[0.3, 0.5, 0.2])
            internet = np.random.choice(['3G/Spotty', 'No Internet'], p=[0.4, 0.6])
            electricity = np.random.randint(2, 8)

        # 3. Calculate Impact on Grades (The Simulation Logic)
        # ---------------------------------------------------------
        # Base Student IQ/Aptitude (Normal distribution, mean 75)
        base_iq_score = np.random.normal(75, 10) 
        
        # Calculate "Hardship Penalty" or "Privilege Bonus"
        tech_modifier = 0
        
        # Device Impact
        if device == 'Laptop': tech_modifier += 10          
        elif device == 'Shared Device': tech_modifier -= 10 
        elif device == 'None': tech_modifier -= 25  # Fixed: changed 'else' to 'elif'
        
        # Internet Impact
        if internet == 'Fiber/DSL': tech_modifier += 5
        elif internet == 'No Internet': tech_modifier -= 15
        
        # Electricity Impact
        tech_modifier += (electricity - 12) * 0.5 

        # Calculate Final Grade
        final_grade = base_iq_score + tech_modifier
        final_grade = max(0, min(100, final_grade)) 

        # Determine Pass/Fail Status
        status = 'Pass' if final_grade >= 50 else 'Fail'

        data.append([student_id, location, device, internet, electricity, round(final_grade, 2), status])

    # 4. Save Data
    # ---------------------------------------------------------
    columns = ['Student_ID', 'Location', 'Device_Type', 'Internet_Type', 'Electricity_Hours', 'Final_Grade', 'Status']
    df = pd.DataFrame(data, columns=columns)
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df.to_csv(output_path, index=False)
    # Removed emojis here as well
    print(f"[SUCCESS] Data saved successfully to: {output_path}")
    print(df.head())
    return df

# Main execution block
if __name__ == "__main__":
    generate_lebanon_student_data()
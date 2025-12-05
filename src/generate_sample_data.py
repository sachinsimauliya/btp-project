"""Script to generate sample CSV data for additional crops"""
import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)

# Crops to generate data for
crops = ['Rice', 'Maize', 'Soybean', 'Groundnut', 'Onion', 'Potato', 'Tomato', 'Chilli', 'Turmeric', 'Mustard']

# Base WPI values for different crops (realistic ranges)
base_wpis = {
    'Rice': 120,
    'Maize': 110,
    'Soybean': 130,
    'Groundnut': 125,
    'Onion': 140,
    'Potato': 115,
    'Tomato': 150,
    'Chilli': 160,
    'Turmeric': 180,
    'Mustard': 135
}

# Directory path
data_dir = os.path.join(os.path.dirname(__file__), 'Crop_Data_set')
os.makedirs(data_dir, exist_ok=True)

# Generate data for each crop
for crop in crops:
    # Generate 7 years of monthly data (84 months)
    months = np.tile(np.arange(1, 13), 7)
    years = np.repeat(np.arange(2012, 2019), 12)
    
    # Generate realistic rainfall data
    rainfall = np.random.normal(150, 80, 84)
    rainfall = np.clip(rainfall, 0, 500)  # Clip to reasonable range
    
    # Generate WPI based on base value, rainfall pattern, and some randomness
    base_wpi = base_wpis.get(crop, 120)
    wpi = (base_wpi + 
           np.random.normal(0, 10, 84) +  # Base variation
           (rainfall - 150) * 0.1 +       # Rainfall effect
           np.random.normal(0, 5, 84))     # Additional noise
    
    # Create DataFrame
    df = pd.DataFrame({
        'Month': months,
        'Year': years,
        'Rainfall': np.round(rainfall, 1),
        'WPI': np.round(wpi, 1)
    })
    
    # Save to CSV
    csv_path = os.path.join(data_dir, f'{crop}.csv')
    df.to_csv(csv_path, index=False)
    print(f'Generated {csv_path} with {len(df)} records')

print(f'\nSuccessfully generated CSV files for {len(crops)} crops!')


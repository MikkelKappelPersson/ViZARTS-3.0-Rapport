import pandas as pd
import os

# Define the path to the raw data folder
data_folder = "Data/raw"

# Define the file mappings: (filename, workshop_number)
files = [
    ("ViZARTS 3.0 Lab 3.1 Final Evaluation (Responses) - Form Responses 1.csv", 1),
    ("ViZARTS 3.0 Lab 3.2 Final Evaluation (Responses) - Form Responses 1.csv", 2),
    ("ViZARTS 3.0 Lab 3.3 Final Evaluation (Responses) - Form Responses 1.csv", 3),
    ("ViZARTS 3.0 Lab 3.4 Final Evaluation (Responses) - Form Responses 1.csv", 4),
]

# Read and consolidate all data
dfs = []
for filename, workshop_num in files:
    filepath = os.path.join(data_folder, filename)
    if os.path.exists(filepath):
        df = pd.read_csv(filepath)
        df['Workshop'] = workshop_num
        dfs.append(df)
        print(f"Loaded {filename} - {len(df)} rows")
    else:
        print(f"Warning: {filepath} not found")

# Concatenate all dataframes
consolidated_df = pd.concat(dfs, ignore_index=True)

# Save to a new file
output_path = "Data/processed/consolidated_responses.csv"
os.makedirs(os.path.dirname(output_path), exist_ok=True)
consolidated_df.to_csv(output_path, index=False)

print(f"\n✓ Consolidated data saved to {output_path}")
print(f"Total rows: {len(consolidated_df)}")
print(f"Total columns: {len(consolidated_df.columns)}")
print(f"\nFirst few columns: {list(consolidated_df.columns[:5])}")
print(f"\nWorkshop distribution:")
print(consolidated_df['Workshop'].value_counts().sort_index())

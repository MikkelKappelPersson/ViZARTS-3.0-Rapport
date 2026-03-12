import pandas as pd
import numpy as np
import re
from pathlib import Path

# Read the CSV file
csv_path = Path("Data/processed/consolidated_responses_merged.csv")
df = pd.read_csv(csv_path)

# Function to check if a column is quantitative
def is_quantitative_column(col_name, col_data):
    """Check if a column contains primarily numeric/quantitative data."""
    # Skip the first three columns
    if col_name in ['Timestamp', 'Workshop', 'Full name']:
        return False
    
    # Count non-empty values
    non_empty = col_data.dropna()
    non_empty = non_empty[non_empty != '']
    
    if len(non_empty) == 0:
        return False
    
    # Check if values look numeric (integers, floats, or simple text like "Yes"/"No")
    numeric_count = 0
    for val in non_empty:
        val_str = str(val).strip()
        # Check for numeric patterns (including decimals and "hours")
        if re.match(r'^[\d.]+\s*(hours?)?$', val_str, re.IGNORECASE):
            numeric_count += 1
        # Check for Yes/No
        elif val_str.lower() in ['yes', 'no']:
            numeric_count += 1
    
    # If more than 70% are numeric-like, classify as quantitative
    return numeric_count / len(non_empty) > 0.7

# Separate quantitative and qualitative columns
quantitative_cols = ['Timestamp', 'Workshop', 'Full name']
qualitative_cols = ['Timestamp', 'Workshop', 'Full name']

for col in df.columns[3:]:  # Skip first three columns
    if is_quantitative_column(col, df[col]):
        quantitative_cols.append(col)
    else:
        qualitative_cols.append(col)

print(f"Quantitative columns ({len(quantitative_cols)}):")
for col in quantitative_cols[3:]:
    print(f"  - {col}")

print(f"\nQualitative columns ({len(qualitative_cols)}):")
for col in qualitative_cols[3:]:
    print(f"  - {col}")

# Create quantitative CSV
df_quantitative = df[quantitative_cols]
output_csv = Path("Data/processed/consolidated_responses_quantitative.csv")
df_quantitative.to_csv(output_csv, index=False)
print(f"\n✓ Quantitative CSV saved to: {output_csv}")

# Create qualitative CSV (wide format - questions as columns)
df_qualitative = df[qualitative_cols].copy()

output_csv_qual = Path("Data/processed/consolidated_responses_qualitative.csv")
df_qualitative.to_csv(output_csv_qual, index=False)
print(f"✓ Qualitative CSV saved to: {output_csv_qual}")
print(f"  Shape: {df_qualitative.shape} (rows, columns)")
print(f"  Participants: {len(df_qualitative)}")
print(f"  Questions: {len(qualitative_cols) - 3}")

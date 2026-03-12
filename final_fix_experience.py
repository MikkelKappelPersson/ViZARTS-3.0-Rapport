#!/usr/bin/env python3
"""
Comprehensive fix for remaining professional experience values.
"""
import pandas as pd
from pathlib import Path

csv_path = Path("/home/mikkelkp/Projects/ViZARTS 3.0 Rapport/Data/applications/processed/consolidated_applications-manual.csv")
df = pd.read_csv(csv_path, encoding='utf-8')

# List of corrections needed: (name_pattern, new_value)
corrections = [
    ('Liselotte Justesen', 35),
    ('Felix Drott', 15),
    ('Jacob Stig olsson', 28),
]

print("Applying remaining corrections:\n")
for name_pattern, expected_value in corrections:
    matches = df[df['Full name'].str.contains(name_pattern, na=False, case=False)]
    for idx, row in matches.iterrows():
        old_value = df.loc[idx, 'proffesional experience']
        df.loc[idx, 'proffesional experience'] = expected_value
        print(f"✓ {row['Full name']}: {old_value} → {expected_value} years")

# Save
df.to_csv(csv_path, index=False, encoding='utf-8', quoting=1)
print(f"\nFile saved: {csv_path}")

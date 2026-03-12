import pandas as pd
import os

# Define the paths
raw_folder = "Data/applications/raw"
processed_folder = "Data/applications/processed"

# Define the application files and their corresponding workshop numbers
application_files = [
    ("mik ViZARTS 3.0 Workshop 1 Ansøgning (Responses) - Form Responses 1.csv", 1),
    ("mik ViZARTS 3.0 Workshop 2 Ansøgning (Responses) - Form Responses 1.csv", 2),
    ("mik ViZARTS 3.0 Workshop 3 Ansøgning (Responses) - Formularsvar 1.csv", 3),
    ("mik ViZARTS 3.0 Workshop 4 Ansøgning (Responses) - Form Responses 1.csv", 4),
]

all_dfs = []

# Process each file
for filename, workshop_num in application_files:
    filepath = os.path.join(raw_folder, filename)
    if os.path.exists(filepath):
        try:
            df = pd.read_csv(filepath)
            
            # Insert Workshop column after Timestamp (usually first column)
            if 'Timestamp' in df.columns:
                df.insert(1, 'Workshop', workshop_num)
            else:
                df['Workshop'] = workshop_num
                
            all_dfs.append(df)
            print(f"Loaded {filename} - {len(df)} rows (Workshop {workshop_num})")
            
            # Also save individual processed files for reference
            individual_output = os.path.join(processed_folder, f"workshop_{workshop_num}_applications_processed.csv")
            os.makedirs(os.path.dirname(individual_output), exist_ok=True)
            df.to_csv(individual_output, index=False)
        except Exception as e:
            print(f"Error processing {filename}: {e}")
    else:
        print(f"Warning: {filepath} not found")

# Consolidate all applications if any were loaded
if all_dfs:
    # Some columns might differ slightly across forms, concat handles this by filling NaNs
    consolidated_apps = pd.concat(all_dfs, ignore_index=True)
    
    output_path = os.path.join(processed_folder, "consolidated_applications.csv")
    consolidated_apps.to_csv(output_path, index=False)
    
    print(f"\n✓ Consolidated applications saved to {output_path}")
    print(f"Total applications: {len(consolidated_apps)}")
    print(f"\nWorkshop breakdown:")
    print(consolidated_apps['Workshop'].value_counts().sort_index())
else:
    print("No application files were found or processed.")

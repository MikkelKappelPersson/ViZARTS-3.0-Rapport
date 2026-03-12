import pandas as pd
from deep_translator import GoogleTranslator
import os

def translate_text(text, target_lang='da'):
    if pd.isna(text) or str(text).strip() == "" or str(text).isnumeric():
        return text
    try:
        # GoogleTranslator is free and doesn't require an API key
        translated = GoogleTranslator(source='auto', target=target_lang).translate(str(text))
        return translated
    except Exception as e:
        print(f"Error translating '{text}': {e}")
        return text

def main():
    input_file = "Data/processed/consolidated_responses_qualitative.csv"
    output_file = "Data/processed/consolidated_responses_qualitative_da.csv"
    
    if not os.path.exists(input_file):
        print(f"Input file {input_file} not found.")
        return

    print(f"Reading {input_file}...")
    # Read the CSV. Some columns might have messy data, so we use low_memory=False
    df = pd.read_csv(input_file, low_memory=False)
    
    # We want to translate all answers, but keep questions (headers) in English.
    # The first row of data starts at index 0.
    # We iterate through each cell and translate if it's a string and not the header.
    
    total_cells = df.size
    processed_cells = 0
    
    print("Starting translation (this might take a while depending on the number of rows)...")
    
    # Apply translation to all columns
    # We skip the columns that are likely IDs, Timestamps, or names if possible, 
    # but the request says "all answers", so let's translate everything EXCEPT the headers.
    
    for col in df.columns:
        print(f"Translating column: {col[:50]}...")
        # Skip translation for 'Timestamp' and 'Full name' or 'Workshop' if they exist to save time/api calls
        if col.lower() in ['timestamp', 'workshop', 'full name']:
            continue
            
        df[col] = df[col].apply(translate_text)
        
    print(f"Saving translated data to {output_file}...")
    df.to_csv(output_file, index=False)
    print("Done!")

if __name__ == "__main__":
    main()

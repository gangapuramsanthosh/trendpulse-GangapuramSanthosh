import pandas as pd
import json
from datetime import datetime

def clean_and_extract_data(input_file="task1_raw_data.json", output_file="task2_cleaned_data.csv"):
    print("Loading raw data from Task 1...")
    
    # Loading the raw JSON data
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
    except FileNotFoundError:
        print(f"Error: Could not find '{input_file}'. Make sure you ran Task 1 first!")
        return

    # converting the dictionary of lists into a single list of dictionaries
    all_records = []
    for category, stories in raw_data.items():
        for story in stories:
            story['category'] = category
            all_records.append(story)
            
    # converting the data to a Pandas DataFrame
    df = pd.DataFrame(all_records)
    
    if df.empty:
        print("No data found in the input file.")
        return

    print("\nCleaning data and handling missing fields...")
    
    # Handliling the missing fields by filling them with default values and ensuring correct data types
    if 'score' not in df.columns: df['score'] = 0
    if 'descendants' not in df.columns: df['descendants'] = 0
    if 'by' not in df.columns: df['by'] = 'Unknown'
    
    df['score'] = df['score'].fillna(0).astype(int)
    df['descendants'] = df['descendants'].fillna(0).astype(int)
    df['by'] = df['by'].fillna('Unknown')
    
    # renaming columns to match the required output format 
    df = df.rename(columns={
        'id': 'post_id',
        'descendants': 'num_comments',
        'by': 'author'
    })
    
    # Filtering the data to keep only the required columns for Task 2
    cols_to_keep = ['post_id', 'title', 'category', 'score', 'num_comments', 'author']
    df = df[cols_to_keep]
    
    #Enforce Limits and Backfill
    print("Enforcing 25-per-category limits...")
    target_categories = ["technology", "worldnews", "sports", "science", "entertainment"]
    
    # Isolate target categories and use Pandas groupby to grab the first 25 of each
    target_df = df[df['category'].isin(target_categories)]
    extracted_df = target_df.groupby('category').head(25)
    
    # Checkcking if it hits the 125 total story target. If not, backfill from uncategorized until we hit 125 total.
    current_total = len(extracted_df)
    target_total = 125
    
    if current_total < target_total:
        shortfall = target_total - current_total
        print(f"Found {current_total} categorized stories. Backfilling {shortfall} slots from 'uncategorized' pool...")
        
        # Grab the exact amount of shortfall rows from the uncategorized pool
        uncategorized_df = df[df['category'] == 'uncategorized'].head(shortfall).copy()
        
        # Relabel these specific rows to 'general'
        uncategorized_df['category'] = 'general'
        
        # Merge them back into the main DataFrame
        extracted_df = pd.concat([extracted_df, uncategorized_df], ignore_index=True)
        
    # Adding the collected_at timestamp to all rows
    extracted_df['collected_at'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Export to CSV (index=False prevents Pandas from writing row numbers)
    print(f"\nWriting {len(extracted_df)} stories to CSV...")
    extracted_df.to_csv(output_file, index=False, encoding="utf-8")
    
    print(f"\n--- Task 2 Summary ---")
    print(f"Total stories cleaned and saved: {len(extracted_df)}")
    print(f"File saved as '{output_file}'. Ready for Task 3!")

if __name__ == "__main__":
    clean_and_extract_data()
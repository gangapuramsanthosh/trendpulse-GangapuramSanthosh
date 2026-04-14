import os
import pandas as pd
from datetime import datetime

def save_to_json(input_file="task2_cleaned_data.csv"):
    print(f"Loading cleaned data from '{input_file}'...")
    
    # Load the CSV generated in Task 2 using Pandas
    try:
        df = pd.read_csv(input_file)
    except FileNotFoundError:
        print(f"Error: Could not find '{input_file}'. Make sure you ran Task 2 first!")
        return

    # 1. Create the 'data/' folder if it doesn't exist
    output_dir = "data"
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Created directory: {output_dir}/")
        
    # 2. Generate the dynamic date-stamped filename
    # %Y%m%d formats the date as YYYYMMDD (e.g., 20240115)
    current_date = datetime.now().strftime("%Y%m%d")
    output_filename = f"{output_dir}/trends_{current_date}.json"
    
    print("\nConverting and saving data...")
    
    # 3. Save the Pandas DataFrame straight to JSON
    # orient="records" formats the JSON as a clean list of dictionaries
    df.to_json(output_filename, orient="records", indent=4)
    
    # 4. Print the total number of stories collected
    total_stories = len(df)
    
    print(f"\n--- Task 3 Summary ---")
    print(f"Total stories collected: {total_stories}")
    print(f"Data successfully saved to: '{output_filename}'")

if __name__ == "__main__":
    save_to_json()
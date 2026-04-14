The project is broken down into three sequential tasks. Each script uses the output from the previous one.

Task 1: Fetch JSON (task1_data_collection.py)
Connects to the HackerNews API.

Fetches the IDs of the top 500 trending stories.

Downloads the details for each story, categorizing them via keyword matching.

Output: task1_raw_data.json

Task 2: Clean CSV (task2_cleanCSV.py)
Ingests the raw JSON payload.

Uses Pandas to clean missing fields (e.g., stories with zero comments).

Enforces a limit of 25 stories per category, backfilling with "general" stories to ensure a minimum yield of 125 total rows.

Appends a collected_at timestamp.

Output: task2_cleaned_data.csv

Task 3: Save to Database (task3_save_json_file.py)
Reads the cleaned tabular CSV data.

Automatically generates a data/ directory if one does not exist.

Converts the data back into a highly structured JSON array.

Output: data/trends_YYYYMMDD.json (Dynamic date-stamped file)
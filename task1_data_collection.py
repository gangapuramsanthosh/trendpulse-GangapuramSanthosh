import requests
import time
import json
import re

#  Definining the categories and their keywords to use it for categorization for the future use.
CATEGORIES = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

# settingup the API Headers
HEADERS = {"User-Agent": "TrendPulse/1.0"}

# fetching stories from the HackerNews API with a limit of 500 stories.
def fetch_top_stories(limit=500):
    """Fetches the top story IDs from HackerNews."""
    print("Fetching top story IDs...")
    url = "https://hacker-news.firebaseio.com/v0/topstories.json"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        # Return only the first 500 IDs
        return response.json()[:limit]
    except requests.RequestException as e:
        print(f"Failed to fetch top stories: {e}")
        return []

def fetch_story_details(story_ids):
    """Fetches the details for a list of story IDs."""
    print(f"Fetching details for {len(story_ids)} stories. This may take a minute...")
    stories = []
    
    for story_id in story_ids:
        url = f"https://hacker-news.firebaseio.com/v0/item/{story_id}.json"
        try:
            response = requests.get(url, headers=HEADERS)
            response.raise_for_status()
            story_data = response.json()
            
            # Ensure the story is valid and has a title
            if story_data and 'title' in story_data:
                stories.append(story_data)
                
        except requests.RequestException as e:
            # Print failure but don't crash the script
            print(f"Failed to fetch story {story_id}: {e}")
            continue
            
    return stories

#  this function Groups stories into categories based on keywords in the title.
def categorize_stories(stories):
    print("\nCategorizing stories...")
    
    # Initialize dictionary to hold grouped data
    grouped_stories = {category: [] for category in CATEGORIES}
    grouped_stories["uncategorized"] = []
    
    categorized_ids = set()

    # Looping through the each ca
    for category, keywords in CATEGORIES.items():
        print(f"Processing category: {category}...")
        
        # Wait 2 seconds between each category loop
        time.sleep(2) 
        
        # Create a regex pattern to match whole words (case-insensitive)
        # This prevents "AI" from accidentally matching words like "trail"
        escaped_keywords = [re.escape(kw) for kw in keywords]
        pattern = re.compile(r'\b(' + '|'.join(escaped_keywords) + r')\b', re.IGNORECASE)
        
        for story in stories:
            story_id = story.get("id")
            
            # Skip if we already assigned this story to a previous category
            if story_id in categorized_ids:
                continue
                
            title = story.get("title", "")
            
            # If the regex finds a keyword match in the title
            if pattern.search(title):
                grouped_stories[category].append(story)
                categorized_ids.add(story_id)
                
    # Dump remaining stories into 'uncategorized'
    for story in stories:
        if story.get("id") not in categorized_ids:
            grouped_stories["uncategorized"].append(story)
            
    return grouped_stories

def main():
    # Step 1: Get top 500 story IDs
    top_ids = fetch_top_stories(limit=500)
    if not top_ids:
        print("No IDs fetched. Exiting.")
        return

    # Step 2: Fetch individual details
    raw_stories = fetch_story_details(top_ids)

    # Step 3: Categorize
    categorized_data = categorize_stories(raw_stories)

    #just summarizig the output with a detailed count of each category and the total matches found.
    print("\n--- Task 1 Summary ---")
    total_categorized = 0
    for category, items in categorized_data.items():
        count = len(items)
        print(f"{category.capitalize():<15}: {count} stories")
        if category != "uncategorized":
            total_categorized += count
            
    print(f"\nTotal matches found: {total_categorized}")

    # saving it to a JSON file to execute the task 2.
    output_filename = "task1_raw_data.json"
    with open(output_filename, "w", encoding="utf-8") as f:
        json.dump(categorized_data, f, indent=4)
    print(f"Saved payload to '{output_filename}' for Task 2.")

if __name__ == "__main__":
    main()
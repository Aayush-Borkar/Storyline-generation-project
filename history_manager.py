# history_manager.py
import csv
import os

def save_story_to_history(beginning, middle, ending, genres, story):
    if not os.path.exists("stories"):
        os.makedirs("stories")
    filepath = os.path.join("stories", "story_history.csv")
    header = ["Beginning", "Middle", "Ending", "Genres", "Generated Story"]
    row = [beginning, middle, ending, ', '.join(genres), story]

    file_exists = os.path.isfile(filepath)
    with open(filepath, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(header)
        writer.writerow(row)
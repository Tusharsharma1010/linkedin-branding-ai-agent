import json
import os

POSTS_PATH = "static/sample_posts.json"

def load_scheduled_posts():
    if not os.path.exists(POSTS_PATH):
        return []
    with open(POSTS_PATH, "r") as f:
        return json.load(f)

def save_scheduled_post(content, scheduled_datetime):
    data = load_scheduled_posts()
    data.append({
        "content": content,
        "datetime": scheduled_datetime
    })
    with open(POSTS_PATH, "w") as f:
        json.dump(data, f, indent=2)

import json
import urllib.request
from datetime import datetime, timezone

BASE_API = "https://" + "firebaseio.com"
HN_ITEM = "https://" + "ycombinator.com"

def get_top_stories(limit=5):
    url = f"{BASE_API}/topstories.json"
    with urllib.request.urlopen(url) as response:
        story_ids = json.loads(response.read().decode())[:limit]

    stories = []
    for sid in story_ids:
        item_url = f"{BASE_API}/item/{sid}.json"
        with urllib.request.urlopen(item_url) as item_res:
            item = json.loads(item_res.read().decode())
            title = item.get("title", "No Title")
            link = item.get("url", f"{HN_ITEM}{sid}")
            stories.append(f"- [{title}]({link})")
    return "\n".join(stories)

now = datetime.now(timezone.utc).strftime("%Y-%m-%d")
news_list = get_top_stories(5)

readme_content = f"""### Hi there 👋 I'm ThePerspicacious

- 🔭 Currently working through **CS50's Introduction to Programming with Python (CS50P)**
- 🌱 Learning Python, automation, and software fundamentals

---

### 📰 Top Tech Headlines ({now})
{news_list}
"""

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme_content)

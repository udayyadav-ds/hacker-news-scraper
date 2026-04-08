import requests
from bs4 import BeautifulSoup
import json

URL = "https://news.ycombinator.com"

def load_passwords():
    pass

def scrape_stories(min_score=0, keyword=None):
    print(f"\n🔍 Scraping Hacker News...")
    response = requests.get(URL)

    if response.status_code != 200:
        print(f"❌ Failed to fetch page. Status: {response.status_code}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    titles = soup.select(".titleline > a")
    scores = soup.select(".score")

    stories = []

    for i, title in enumerate(titles):
        score = int(scores[i].text.replace(" points", "")) if i < len(scores) else 0

        if score < min_score:
            continue

        if keyword and keyword.lower() not in title.text.lower():
            continue

        stories.append({
            "rank": i + 1,
            "title": title.text,
            "link": title["href"],
            "score": score
        })

    return stories

def display_stories(stories):
    if not stories:
        print("❌ No stories found.")
        return

    print(f"\n╔══════════════════════════════════════════════════════╗")
    print(f"            🔥 Hacker News Top Stories                  ")
    print(f"╠══════════════════════════════════════════════════════╣")
    for s in stories:
        print(f"\n  #{s['rank']} {s['title']}")
        print(f"     ⭐ Score : {s['score']}")
        print(f"     🔗 Link  : {s['link']}")
    print(f"\n╚══════════════════════════════════════════════════════╝\n")

def save_to_json(stories):
    with open("stories.json", "w") as f:
        json.dump(stories, f, indent=4)
    print(f"✅ Saved {len(stories)} stories to stories.json")

def menu():
    while True:
        print("""
╔══════════════════════════════════╗
       🔥 Hacker News Scraper      
╠══════════════════════════════════╣
  1. Scrape Top Stories
  2. Scrape with Minimum Score
  3. Search by Keyword
  4. Save Results to JSON
  5. Exit
╚══════════════════════════════════╝""")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            stories = scrape_stories()
            display_stories(stories)

        elif choice == "2":
            min_score = input("Enter minimum score: ").strip()
            min_score = int(min_score) if min_score.isdigit() else 0
            stories = scrape_stories(min_score=min_score)
            display_stories(stories)

        elif choice == "3":
            keyword = input("Enter keyword (e.g. AI, Python, Linux): ").strip()
            if not keyword:
                print("❌ Keyword cannot be empty.")
                continue
            stories = scrape_stories(keyword=keyword)
            if not stories:
                print(f"❌ No stories found for '{keyword}'")
            else:
                print(f"\n✅ Found {len(stories)} stories matching '{keyword}'")
                display_stories(stories)

        elif choice == "4":
            stories = scrape_stories()
            save_to_json(stories)

        elif choice == "5":
            print("👋 Bye!")
            break

        else:
            print("❌ Invalid choice. Pick 1-5.")

if __name__ == "__main__":
    menu()
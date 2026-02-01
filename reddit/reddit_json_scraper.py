import requests
import csv
import time

# -------- CONFIG --------
SUBREDDIT = "python"
BASE_URL = f"https://www.reddit.com/r/{SUBREDDIT}.json"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (learning scraper)"
}
PAGES = 3
DELAY = 2
# ------------------------

after = None

with open("reddit_posts.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Author", "Upvotes", "Comments", "Post URL"])

    for page in range(PAGES):
        print(f"Scraping page {page + 1}")

        params = {"after": after} if after else {}
        response = requests.get(BASE_URL, headers=HEADERS, params=params)

        if response.status_code != 200:
            print("Failed to fetch data")
            break

        data = response.json()
        posts = data["data"]["children"]

        for post in posts:
            post_data = post["data"]

            title = post_data["title"]
            author = post_data["author"]
            upvotes = post_data["score"]
            comments = post_data["num_comments"]
            post_url = "https://www.reddit.com" + post_data["permalink"]

            writer.writerow([title, author, upvotes, comments, post_url])

        # pagination cursor
        after = data["data"]["after"]

        if not after:
            break

        time.sleep(DELAY)

print("Reddit JSON scraping completed ✅")

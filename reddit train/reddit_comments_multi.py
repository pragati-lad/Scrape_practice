import requests
import csv
import time

URLS = [
    "https://www.reddit.com/r/mumbai/comments/ysxtcy/why_are_mumbai_locals_always_late_and_why_doesnt.json",
    "https://www.reddit.com/r/navimumbai/comments/1qn9ir0/ac_local_35_mins_late_during_non_peak_hours.json"
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (learning scraper)"
}

def extract_comments(comment_list, collected):
    for item in comment_list:
        if item["kind"] != "t1":
            continue

        data = item["data"]
        body = data.get("body")

        if body:
            collected.append(body)

        replies = data.get("replies")
        if isinstance(replies, dict):
            extract_comments(replies["data"]["children"], collected)

all_comments = []

for url in URLS:
    print(f"Scraping comments from: {url}")

    response = requests.get(url, headers=HEADERS)
    data = response.json()

    comment_tree = data[1]["data"]["children"]
    extract_comments(comment_tree, all_comments)

    time.sleep(2)  # be polite

with open("mumbai_local_all_comments.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["comment"])
    for c in all_comments:
        writer.writerow([c])

print(f"Total comments scraped: {len(all_comments)} ✅")

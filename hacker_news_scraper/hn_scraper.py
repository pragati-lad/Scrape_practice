import requests
from bs4 import BeautifulSoup
import csv
import time
import logging
import config

# ---------- LOGGING SETUP ----------
logging.basicConfig(
    filename=config.LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Hacker News scraper started")

current_url = config.BASE_URL

with open(config.OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Link", "Points", "Author", "Posted"])

    for page in range(config.PAGES_TO_SCRAPE):
        logging.info(f"Scraping page {page + 1}")
        print(f"Scraping page {page + 1}")

        try:
            response = requests.get(current_url)
            response.raise_for_status()
        except Exception as e:
            logging.error(f"Failed to fetch page: {current_url} | Error: {e}")
            break

        soup = BeautifulSoup(response.text, "html.parser")
        stories = soup.find_all("tr", class_="athing")
        logging.info(f"Found {len(stories)} stories")

        for story in stories:
            try:
                # ---- Title & link ----
                title_tag = story.find("span", class_="titleline").find("a")
                title = title_tag.text
                link = title_tag["href"]

                # ---- Metadata row ----
                meta_row = story.find_next_sibling("tr")
                subtext = meta_row.find("td", class_="subtext")

                # Points
                points_tag = subtext.find("span", class_="score")
                points = points_tag.text if points_tag else "0 points"

                # Author
                author_tag = subtext.find("a", class_="hnuser")
                author = author_tag.text if author_tag else "Unknown"

                # Time
                time_tag = subtext.find("span", class_="age")
                time_posted = time_tag.text if time_tag else "Unknown"

                writer.writerow([title, link, points, author, time_posted])

            except Exception as e:
                logging.warning(f"Skipping a story due to error: {e}")
                continue

        # ---- Pagination ----
        more_link = soup.find("a", class_="morelink")
        if more_link:
            current_url = "https://news.ycombinator.com/" + more_link["href"]
            time.sleep(config.DELAY)
        else:
            logging.info("No more pages found")
            break

logging.info("Hacker News scraper finished successfully")
print("Scraping completed ✅")

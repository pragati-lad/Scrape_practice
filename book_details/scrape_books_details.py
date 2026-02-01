import requests
from bs4 import BeautifulSoup
import csv
import time


# Map text ratings to numeric values
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

base_url = "http://books.toscrape.com/"
current_url = base_url

with open("books_details.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "Title",
        "Price",
        "Rating",
        "Availability",
        "Category",
        "Description"
    ])

    # -------- OUTER LOOP (PAGINATION) --------
    # This loop moves page by page using the "Next" button
    while True:
        response = requests.get(current_url)
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        # -------- INNER LOOP (BOOK LISTING PAGE) --------
        # This loop goes through each book on the current page
        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text.replace("£", "")
            availability = book.find("p", class_="instock availability").text.strip()

            rating_class = book.find("p", class_="star-rating")["class"]
            rating = rating_map[rating_class[1]]

            # -------- NESTED REQUEST (DETAIL PAGE SCRAPING) --------
            # For EACH book, we now:
            # 1. Get the link to the book's detail page
            # 2. Send a new HTTP request to that page
            # 3. Scrape extra information (category & description)

            book_link = book.h3.a["href"]
            book_url = base_url + "catalogue/" + book_link

            time.sleep(1)  # polite delay before requesting detail page
            detail_response = requests.get(book_url)

            detail_soup = BeautifulSoup(detail_response.text, "html.parser")

            # Scrape book description from detail page
            desc_tag = detail_soup.find("meta", attrs={"name": "description"})
            description = desc_tag["content"].strip() if desc_tag else "Not available"

            # Scrape book category from breadcrumb navigation
            breadcrumbs = detail_soup.select("ul.breadcrumb li a")

            if len(breadcrumbs) > 2:
                category = breadcrumbs[2].text
            else:
                category = "Unknown"


            # Save all collected data to CSV
            writer.writerow([
                title,
                price,
                rating,
                availability,
                category,
                description
            ])

        # -------- PAGINATION CONTROL --------
        # Move to the next page if it exists
        next_button = soup.find("li", class_="next")
        if next_button:
            next_link = next_button.find("a")["href"]
            current_url = base_url + next_link
        else:
            break

print("Books detail scraping completed successfully ✅")

import requests
from bs4 import BeautifulSoup
import csv

# Convert text ratings to numbers
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

base_url = "http://books.toscrape.com/"
current_url = base_url

with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Rating", "Availability"])

    while True:
        response = requests.get(current_url)
        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            availability = book.find("p", class_="instock availability").text.strip()

            rating_class = book.find("p", class_="star-rating")["class"]
            rating_text = rating_class[1]
            rating = rating_map[rating_text]

            writer.writerow([title, price, rating, availability])

        next_button = soup.find("li", class_="next")
        if next_button:
            next_link = next_button.find("a")["href"]
            current_url = base_url + next_link
        else:
            break

print("Books scraping completed successfully ✅")

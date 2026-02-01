# Import required libraries
# requests: used to send HTTP requests to the website
# BeautifulSoup: used to parse and extract data from HTML
import requests
from bs4 import BeautifulSoup
import csv

# Base URL of the website
base_url = "http://quotes.toscrape.com"
current_url = base_url  # Start from the first page

# Create and open a CSV file to store scraped data
with open("reviews.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Write header row in CSV
    writer.writerow(["Review", "Author"])

    # Loop through all pages until no "Next" button is found
    while True:
        # Send request to the current page
        response = requests.get(current_url)

        # Parse the HTML content
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all quotes and authors using HTML classes
        quotes = soup.find_all("span", class_="text")
        authors = soup.find_all("small", class_="author")

        # Write each quote and its author into the CSV file
        for i in range(len(quotes)):
            writer.writerow([quotes[i].text, authors[i].text])

        # Check if a "Next" page button exists
        next_button = soup.find("li", class_="next")

        if next_button:
            # Extract next page URL and update current_url
            next_link = next_button.find("a")["href"]
            current_url = base_url + next_link
        else:
            # Stop the loop if no next page is available
            break

# Final confirmation message
print("All pages scraped successfully and saved to reviews.csv")

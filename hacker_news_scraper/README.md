# Hacker News Web Scraper

This project is a Python-based web scraper that collects stories from Hacker News.

## Scraped Website
- https://news.ycombinator.com/

## Features
- Scrapes story title and link
- Extracts points, author, and time posted
- Handles complex HTML where story data is spread across multiple table rows
- Supports pagination using the "More" button
- Saves data into a CSV file
- Uses a config-driven approach for URLs, delays, and page count
- Implements logging to track progress and handle errors gracefully

## Output Files
- `hacker_news.csv` – scraped data
- `scraper.log` – execution logs

## Technologies Used
- Python
- Requests
- BeautifulSoup
- CSV
- Logging



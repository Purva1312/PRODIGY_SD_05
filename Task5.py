import requests
from bs4 import BeautifulSoup
import csv

# URL of the website to scrape
URL = "http://books.toscrape.com/catalogue/category/books_1/index.html"

# Send a request to the website
response = requests.get(URL)
soup = BeautifulSoup(response.content, "html.parser")

# Find all product containers
products = soup.find_all("article", class_="product_pod")

# Prepare CSV file
csv_file = "products.csv"
csv_columns = ["Product Name", "Price", "Rating"]

with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=csv_columns)
    writer.writeheader()

    for product in products:
        # Extract product name
        name = product.h3.a["title"]
        
        # Extract price
        price = product.find("p", class_="price_color").text
        
        # Extract rating
        rating = product.find("p", class_="star-rating")["class"][1]
        
        # Write row to CSV
        writer.writerow({
            "Product Name": name,
            "Price": price,
            "Rating": rating
        })

print(f"Scraping complete! Data saved to {csv_file}")

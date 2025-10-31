import requests
from bs4 import BeautifulSoup
import json
import csv

def scrape_books(url):
    # Send GET request
    response = requests.get(url)
    response.encoding = "utf-8"  # ensure proper encoding for £ and other characters
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Find all books on the page
    books = soup.find_all("article", class_="product_pod")
    
    all_books = []  # list to store book dictionaries
    
    for book in books:
        # Extract book title
        title = book.h3.a["title"]
        
        # Extract price
        price = book.find("p", class_="price_color").text.strip()
        
        # Extract availability
        availability = book.find("p", class_="instock availability").text.strip()
        
        # Extract image link and convert relative URL to absolute
        img_tag = book.find("img")
        img_src = img_tag["src"]
        img_link = "https://books.toscrape.com/" + img_src.replace("../", "")
        
        # Store book data in a dictionary
        book_data = {
            "title": title,
            "price": price,
            "availability": availability,
            "image_link": img_link
        }
        
        all_books.append(book_data)
    
    return all_books

# URL of the website
url = "https://books.toscrape.com/"
all_books = scrape_books(url)

# Save as JSON
with open("books.json", "w", encoding="utf-8") as f:
    json.dump(all_books, f, ensure_ascii=False, indent=4)

# Save as CSV
with open("books.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["title", "price", "availability", "image_link"])
    writer.writeheader()
    writer.writerows(all_books)

print("Scraping completed! Data saved to 'books.json' and 'books.csv'.")

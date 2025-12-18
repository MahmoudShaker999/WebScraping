import requests
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com/"
response = requests.get(url)
print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

book_list = []

for book in books:
    title = book.h3.a['title']
    price = book.find("p", class_="price_color").text
    book_list.append((title, price))

print("Books found on the first page:")
for title, price in book_list:
    print(f"{title} — Price: {price}")

with open("books.csv", "w", newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["Title", "Price"])
    writer.writerows(book_list)

print("Saved data to books.csv successfully!")

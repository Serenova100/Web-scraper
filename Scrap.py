import requests
from bs4 import BeautifulSoup
import csv


url = "https://books.toscrape.com/index.html"
reponse = requests.get(url)
html = reponse.text
soup = BeautifulSoup(html, "html.parser")
books = soup.find_all("article", class_="product_pod")

data = []
for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.p["class"][1]
    data.append([title, price, rating])

with open("books.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Rating"])
    writer.writerows(data)
    
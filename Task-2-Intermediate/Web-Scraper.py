import requests 
from bs4 import BeautifulSoup 
import csv
print("Web Scraper Project Started!")
url = "http://books.toscrape.com/"
response = requests.get(url)
response.encoding = "utf-8"
print("Status Code:",response.status_code)

if response.status_code == 200:
    print("Website Connect Successfully!")
    
    soup = BeautifulSoup(response.text,"html.parser")
    books = soup.find_all("article",class_="product_pod")
    
    print("Total Books Found:",len(books))
else:
    print("Unable to connnect to website")

book_data = []

for book in books:
    title = book.find("h3").find("a").get("title")
    price = book.find("p", class_="price_color").text
    rating = book.find("p",class_="star-rating")["class"][1]

    book_data.append([title, price,rating])

with open("books_data.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)

    writer.writerow(["Book Name", "Price", "Rating"])
    writer.writerows(book_data)

print("Data saved successfully!")
print("Total Records Saved:", len(book_data))


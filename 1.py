import requests
from bs4 import BeautifulSoup

url = "https://nsut.ac.in/en/home"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("div", class_="views-element-container block block-views block-views-blockhome-about-us-block-1")

for quote in quotes:
    print(quote.text)

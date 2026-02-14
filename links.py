import requests
from bs4 import BeautifulSoup

url = "https://youtube.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# quotes = soup.find_all("span", class_="text")

# for quote in quotes:
#     print(quote.text)

links = soup.find_all("a")

for link in links:
    print(link)

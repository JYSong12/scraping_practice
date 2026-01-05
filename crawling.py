import requests

url = "https://example-bookstore.com/search?q=python"
response = requests.get(url)
response.raise_for_status()

html = response.text

from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")

books = soup.select("div.book-item")

print(len(books))

import time

def get_page_count(detail_url):
    res = requests.get(detail_url)
    soup = BeautifulSoup(res.text, "html.parser")
    page_info = soup.select_one(".page-info")
    return page_info.get_text(strip=True) if page_info else None

pages = []

for book in books:
    detail_url = book.select_one("a")["href"]
    pages.append(get_page_count(detail_url))
    time.sleep(1)  # 서버 부하 방지

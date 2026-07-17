import requests
from bs4 import BeautifulSoup

url = "https://github.com/sunlightonnight"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

all_links = soup.find_all("a")

file = open("links.txt", "w")
for link in all_links:
    repo_span=link.find("span", class_="repo")
    if repo_span:
        name = repo_span.text.strip()
        urll = link.get("href")
        full_url = "https://github.com" + urll

        file.write(f"Название: {name}\n")
        file.write(f"Ссылка: {urll}\n")
        file.write("-" * 40 + "\n")
file.close()
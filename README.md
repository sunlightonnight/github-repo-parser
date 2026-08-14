# Парсер репозиториев GitHub

Парсер для получения списка всех твоих репозиториев с GitHub и сохранения их в текстовый файл.

A parser to get a list of all your repositories from GitHub and save them to a text file.

---

## Как запустить / How to run

1. Установи Python 3.x
2. Установи библиотеки: `pip install requests beautifulsoup4`
3. Скачай файл `parser.py`
4. Запусти в терминале: `python parser.py`

1. Install Python 3.x
2. Install libraries: `pip install requests beautifulsoup4`
3. Download `parser.py`
4. Run in terminal: `python parser.py`

---

## Что делает / What it does

- Парсит названия и ссылки всех твоих репозиториев / Parses names and links of all your repositories
- Сохраняет результат в файл `links.txt` / Saves the result to a file `links.txt`
- Выводит список с разделителями для удобного чтения / Outputs a list with separators for easy reading

---

## Пример вывода / Example output

Название: guess-number-game
Ссылка: /sunlightonnight/guess-number-game

Название: montana-game
Ссылка: /sunlightonnight/montana-game

Название: calculator
Ссылка: /sunlightonnight/calculator

---

## Код / Code

```python
import requests
from bs4 import BeautifulSoup

url = "https://github.com/sunlightonnight"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

all_links = soup.find_all("a")

file = open("links.txt", "w")
for link in all_links:
    repo_span = link.find("span", class_="repo")
    if repo_span:
        name = repo_span.text.strip()
        urll = link.get("href")
        full_url = "https://github.com" + urll

        file.write(f"Название: {name}\n")
        file.write(f"Ссылка: {urll}\n")
        file.write("-" * 40 + "\n")
file.close()
```
---

## Автор / Author

**sunlightonnight**

---

## Лицензия / License

MIT

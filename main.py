from bs4 import BeautifulSoup
import requests

response = requests.get("https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/")

webpage = response.text

soup = BeautifulSoup(webpage, "lxml")

titles = [title.getText() for title in soup.find_all("h3", class_="title")]

with open("movies.txt", mode="w", encoding="utf-8") as file:
    for title in titles[::-1]:
        file.write(f"{title}\n")


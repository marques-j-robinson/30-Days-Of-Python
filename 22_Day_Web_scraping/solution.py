import json
import requests
from bs4 import BeautifulSoup
url = 'http://www.bu.edu/president/boston-university-facts-stats/'

data = []

response = requests.get(url)
content = response.content
soup = BeautifulSoup(content, 'html.parser')
main = soup.find('main')
for stat_list in main.find_all(class_="bu-stat-list"):
    category = stat_list.find_previous("h4", class_="stat-group-title").get_text(strip=True)
    obj = { "category": category }
    for stat in stat_list.find_all('article'):
        title = stat.find(class_="bu-stat-title").get_text(strip=True)
        value = stat.find(class_="bu-stat-element").get_text(strip=True)
        obj[title] = value
    data.append(obj)
for section in main.find_all(class_="stat-section"):
    category = section.find(class_="stat-group-title").get_text(strip=True)
    obj = { "category": category }
    for li in section.find_all('li'):
        label = li.find(class_="stat-label").get_text(strip=True)
        figure = li.find(class_="stat-figure").get_text(strip=True)
        obj[label] = figure
    data.append(obj)

# with open('./bu_facts.json', 'w', encoding="utf-8") as f:
#     json.dump(data, f, indent=4)

# (https://archive.ics.uci.edu/ml/datasets.php) no longer active site

# ()'https://en.wikipedia.org/wiki/List_of_presidents_of_the_United_States') requires using user agents to scrape. I'm not yet comforable with that yet so may come back and tackle this task when I gain more experience
import requests
from bs4 import BeautifulSoup

def get_holidays():
    headers = {
        "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 YaBrowser/24.10.0.0 Safari/537.36"
    }

    url = "https://kakoysegodnyaprazdnik.ru/"

    re = requests.get(url=url, headers=headers)
    soup = BeautifulSoup(re.content, "lpxml")

    articles_card = soup.find_all("div", class_="main")

    cards_dict = []

    for card in articles_card:
        card_name = card.find("span",itemprop="text").text.strip()
        cards_dict.append(card_name)
    return cards_dict

def get_holiday():
    headers = {
        "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/128.0.0.0 YaBrowser/24.10.0.0 Safari/537.36"
    }

    url = "https://kakoysegodnyaprazdnik.ru/"

    re = requests.get(url=url, headers=headers)
    soup = BeautifulSoup(re.content, "lxml")


    card_name_first = soup.find("span", itemprop="text").text.strip()
    card = f"{card_name_first}"

    return card



















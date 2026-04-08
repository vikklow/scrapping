import requests
from bs4 import BeautifulSoup

KEYWORDS = ['дизайн', 'фото', 'web', 'python']

url = 'https://habr.com/ru/articles/'

headers = {
    'User-Agent': 'Mozilla/5.0'
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, 'html.parser')

articles = soup.find_all('article')

print(f'Найдено статей: {len(articles)}\n')

for article in articles:
    # Заголовок
    title_tag = article.find('h2')
    title = title_tag.text.strip()

    # Ссылка
    link = title_tag.find('a')['href']
    full_link = 'https://habr.com' + link

    # Дата
    date = article.find('time').text.strip()

    # Превью (если есть)
    preview = article.find('div')
    preview_text = preview.text.strip().lower() if preview else ''

    # Объединяем текст
    text_to_search = (title + preview_text).lower()

    # Проверка ключевых слов
    for keyword in KEYWORDS:
        if keyword.lower() in text_to_search:
            print('=' * 60)
            print(f'Дата: {date}')
            print(f'Заголовок: {title}')
            print(f'Ссылка: {full_link}')
            break
import requests
from bs4 import BeautifulSoup

# Определяем список ключевых слов:
KEYWORDS = ['дизайн', 'фото', 'web', 'python']

# Ваш код
url = 'https://habr.com/ru/articles/'

# Отправляем запрос к странице
response = requests.get(url)
response.raise_for_status()  # Проверяем успешность запроса

# Парсим HTML
soup = BeautifulSoup(response.text, 'html.parser')

# Ищем все статьи на странице
articles = soup.find_all('article')

print("Статьи с ключевыми словами:")
print("=" * 50)

for article in articles:
    # Извлекаем заголовок
    title_element = article.find('h2') or article.find('h1') or article.find('a', class_='tm-title__link')
    if not title_element:
        continue

    title = title_element.get_text().strip()

    # Извлекаем ссылку
    link_element = article.find('a', class_='tm-title__link')
    if link_element and link_element.get('href'):
        # Если ссылка относительная, делаем абсолютной
        link = link_element['href']
        if link.startswith('/'):
            link = 'https://habr.com' + link
    else:
        link = "Ссылка не найдена"

    # Извлекаем дату
    date_element = article.find('time')
    date = date_element.get_text().strip() if date_element else "Дата не указана"

    # Извлекаем предпросмотр текста
    preview_element = article.find('div', class_='article-formatted-body') or article.find('div',
                                                                                           class_='tm-article-body')
    preview_text = preview_element.get_text().strip() if preview_element else ""

    # Объединяем весь текст для поиска ключевых слов
    full_text = (title + " " + preview_text).lower()

    # Проверяем наличие ключевых слов
    found_keywords = [keyword for keyword in KEYWORDS if keyword.lower() in full_text]

    # Если найдены ключевые слова - выводим статью
    if found_keywords:
        print(f"{date} – {title} – {link}")
        print(f"Найдены ключевые слова: {', '.join(found_keywords)}")

# Если статьи не найдены
if not any(any(keyword in (article.find('h2').get_text().strip().lower() + " " +
                           (article.find('div', class_='article-formatted-body').get_text().strip().lower()
                           if article.find('div', class_='article-formatted-body') else ""))
               for keyword in KEYWORDS)
           for article in articles if article.find('h2')):
    print("Статьи с указанными ключевыми словами не найдены.")
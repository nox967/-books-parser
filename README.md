# Парсер книг books.toscrape.com

Скрипт на Python собирает книги из каталога учебного сайта [books.toscrape.com](https://books.toscrape.com/)
и сохраняет результат в `books.json`.

## Что умеет

- обходит страницы каталога по кнопке «next» до конца;
- собирает для каждой книги название, цену, валюту, рейтинг и максимальный рейтинг;
- пропускает битые карточки, не падает и пишет о них в лог;
- повторяет запрос при временных сетевых ошибках (до 3 попыток) и делает паузы между запросами;
- если сбор прошёл не до конца, сохраняет то, что успел собрать, и завершается с кодом 1.

## Установка

```bash
git clone https://github.com/ТВОЙ_ЛОГИН/books-parser.git
cd books-parser
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск

```bash
python main.py
```


## Пример результата

Файл `books.json`:

```json
[
    {
        "name": "On the Road (Duluoz Legend)",
        "price": 32.36,
        "currency": "GBP",
        "score": 3,
        "max_score": 5
    }
]
```

## Структура

- `parser.py`: класс `Parser` (загрузка страниц, повторные попытки, разбор карточек книг);
- `main.py`: запуск, логирование и сохранение результата в JSON.

## Стек

Python 3.10+, requests, BeautifulSoup4.





import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import logging
import requests
import re


class Parser:
    RATINGS_MAP = {'One': 1, 'Two': 2, 'Three': 3, 'Four': 4, 'Five': 5}
    CURRENCY_MAP = {'£':'GBP'}
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': 'Mozilla/5.0'})

    def parse(self, url):
        books = []
        skipped_books = 0
        while url:
            logging.info(f"Working on {url}")
            soup = self._get_soup(url)
            if soup is None:
                logging.error(f"Can't parse all of data,url - {url}, parsed {len(books)} books")
                return books, True
            row_books = soup.find_all('article', class_='product_pod')
            for book in row_books:
                book_metadata = self._parse_book(book, url)
                if book_metadata is None:
                    skipped_books += 1
                    continue
                books.append(book_metadata)
            next_button = soup.find('li', class_="next")
            if next_button is None:
                break
            next_url = next_button.find('a').get('href')
            url = urljoin(url, next_url)
            time.sleep(0.3)
        logging.debug(f"Parsed - {len(books)},passed - {skipped_books} books")
        return books, False

    def _get_soup(self, url):
        html = self._get_html(url)
        if html is None:
            return None
        return BeautifulSoup(html, 'html.parser')

    def _get_html(self, url, attempts=3):
        last_error = None
        for attempt in range(1, attempts + 1):
            try:
                response = self.session.get(url, timeout=20)
                response.raise_for_status()
                return response.content
            except requests.exceptions.RequestException as e:
                last_error = e
                status = e.response.status_code if e.response is not None else None
                if status is not None and status < 500:
                    break
                if attempt < attempts:
                    logging.warning(f"Connection error {url} - Reason {e}, Retrying {attempt}/{attempts}")
                    time.sleep(attempt)
        logging.error(f"Connection error {url} - Reason {last_error}")
        return None

    def _parse_book(self, book, url):
        try:
            name = book.find('h3').find("a").get("title")
            if name is None:
                logging.warning(f"Can't parse name of book,url - {url},")
                return None
        except AttributeError:
            logging.warning(f"Can't parse name of book,url - {url},")
            return None

        try:
            price = book.find('p', class_="price_color").text
            parts = [
    re.sub(r"[\d.,\s]", "", price),
    re.sub(r"[^\d.,]", "", price),
            ]
            price_value = float(parts[1])
        except ValueError:
            logging.warning(f"Price is not a number - {name}, url - {url}")
            return None
        except AttributeError:
            logging.warning(f"Can't parse name of price, name of book - {name}, url - {url},")
            return None
        except IndexError:
            logging.warning(f"Can't parse name of price, name of book - {name}, url - {url},")
            return None
        try:
            currency = self.CURRENCY_MAP[parts[0]]
        except KeyError:
            logging.warning(f"Can't parse currency, name of book - {name}, url - {url}")
            return None

        try:
            score = self.RATINGS_MAP[book.select_one('p.star-rating')['class'][1]]
            max_score = len(book.select('p i.icon-star'))
        except (TypeError, KeyError, IndexError):
            logging.warning(f"Can't parse score, name of book - {name}, url - {url}")
            return None

        book_metadata = {"name": name,
                         "price": price_value,
                         "currency": currency,
                         "score": score,
                         "max_score": max_score}

        return book_metadata

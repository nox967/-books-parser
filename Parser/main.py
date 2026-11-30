import sys
import logging
from parser import Parser
import json


def make_json(data, file_name='books.json'):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def main(logging_level=logging.INFO, url='https://books.toscrape.com/catalogue/page-49.html'):
    logging.basicConfig(level=logging_level, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    parser = Parser()
    try:
        result_of_parser = parser.parse(url)
        books = result_of_parser[0]
        is_complete = result_of_parser[1]
        if not books:
            logging.error("No books found")
            sys.exit(1)

        if is_complete:
            logging.warning(f"Can't parse all data")
            make_json(books)
            sys.exit(1)
        make_json(books)
    finally:
        parser.session.close()


if __name__ == "__main__":
    main()

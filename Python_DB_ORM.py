import json
import os

import sqlalchemy
import sqlalchemy as sq
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

from dotenv import load_dotenv

from models import create_tables, Base, Publisher, Book, Shop, Stock, Sale


load_dotenv()
DSN = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
engine = sqlalchemy.create_engine(DSN)

# create_tables(engine)  #  раскомментировать если нужно пересоздать таблицы

# сессия
Session = sessionmaker(bind=engine)
session = Session()


with open('tests_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

all_obj = []

for item in data:
    if item['model'] == "publisher":
        publisher = Publisher(
            id = item['pk'],
            name = item[ "fields"]["name"]
        )
        all_obj.append(publisher)



    elif item['model'] == "book":
        book = Book(
            id = item['pk'],
            title = item[ "fields"]["title"],
            publisher_id = item[ "fields"]["id_publisher"]
        )
        all_obj.append(book)



    elif item['model'] == "shop":
        shop = Shop(
            id = item['pk'],
            name = item["fields"]["name"],
            )
        all_obj.append(shop)


    elif item['model'] == "stock":
        stock = Stock(
            id = item['pk'],
            book_id = item[ "fields"]["id_book"],
            shop_id = item[ "fields"]["id_shop"],
            count = item[ "fields"]["count"]
        )
        all_obj.append(stock)


    elif item['model'] == "sale":
        sale = Sale(
            id = item['pk'],
            price = float(item[ "fields"]["price"]),
            date_sale = item[ "fields"]["date_sale"],
            stock_id = item[ "fields"]["id_stock"],
            count = item[ "fields"]["count"]
        )
        all_obj.append(sale)


try:
    session.add_all(all_obj)
    session.commit()
    print(" Данные успешно сохранены!")
except Exception as e:
    session.rollback()
    print(f" Ошибка: {e}")
finally:
    session.close()
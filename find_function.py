import os

import sqlalchemy
import sqlalchemy as sq
from sqlalchemy import select, or_
from sqlalchemy.orm import Session
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

from dotenv import load_dotenv

from models import create_tables, Base, Publisher, Book, Shop, Stock, Sale


def find_book():
    Pb_name = input("Введи имя автора или его ID для поиска: ")

    load_dotenv()
    DSN = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}/{os.getenv('DB_NAME')}"
    engine = sqlalchemy.create_engine(DSN)


    stmt = (
        select(
            Book.title,
            Shop.name,
            Sale.price,
            Sale.date_sale
            )
        .join(Publisher.books)
        .join(Book.stocks)
        .join(Stock.sales)
        .join(Stock.shop)
    )
    if Pb_name.isdigit():
        stmt = stmt.where(Publisher.id == int(Pb_name))
    else:
         stmt = stmt.where(Publisher.name == Pb_name)



    with Session(engine) as session:
        result = session.execute(stmt)
        find_books = result.all()
        for book, shop, price, date in find_books:
            print(f"{book} | {shop} | {price} | {date}")


if __name__ == "__main__":
    find_book()
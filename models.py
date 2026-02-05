import sqlalchemy
import sqlalchemy as sq
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from datetime import date

Base = declarative_base()


class Publisher(Base):
    __tablename__ = "publishers"

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=100), unique=True)

    books = relationship("Book", back_populates = "publisher")

class Book(Base):
    __tablename__ = "books"

    id = sq.Column(sq.Integer, primary_key=True)
    title = sq.Column(sq.String(length=100), unique=True)
    publisher_id = sq.Column(sq.Integer, sq.ForeignKey("publishers.id"), nullable=False)

    publisher = relationship("Publisher", back_populates="books")
    stocks = relationship("Stock", back_populates="book") # одной книге соответствует много записей в книге склад(т.к. книга продаётся в разных магази)


class Stock(Base):
    __tablename__ = "stocks"

    id = sq.Column(sq.Integer, primary_key=True)
    book_id = sq.Column(sq.Integer, sq.ForeignKey("books.id"), nullable=False)
    shop_id = sq.Column(sq.Integer, sq.ForeignKey("shops.id"), nullable=False)
    count =   sq.Column(sq.Integer, default=0)

    shop = relationship("Shop", back_populates="stocks") # одна запись в книге склада соответствует одному магазину
    book = relationship("Book", back_populates="stocks") # одна запись в книге склада соответствует одной книге
    sales = relationship("Sale", back_populates= "stock")

class Shop(Base):
    __tablename__ = "shops"

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=100), unique=True)

    stocks = relationship("Stock",
                              back_populates="shop")  # одному магазину соответствует много записей в книге склад(т.к. разные книги продают в магазине)


class Sale(Base):
    __tablename__ = "sales"

    id = sq.Column(sq.Integer, primary_key=True)
    price = sq.Column(sq.Numeric(10, 2), nullable=False)
    date_sale = sq.Column(sq.String(30), nullable=False)
    stock_id = sq.Column(sq.Integer, sq.ForeignKey("stocks.id"), nullable=False)
    count = sq.Column(sq.Integer, nullable=False, default=1)

    stock = relationship("Stock", back_populates="sales")


def create_tables(engine):
    Base.metadata.create_all(engine)
    print('Таблицы созданы')



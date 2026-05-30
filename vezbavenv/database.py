from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

URL = 'mysql+mysqlconnector://root:lalici,778@localhost/classicmodels'

engine = create_engine(URL)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
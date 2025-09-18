from sqlmodel import create_engine, Session
from dotenv import load_dotenv
import os

load_dotenv()

MYSQL_URL_USER_SERVICE = os.getenv("MYSQL_URL_USER_SERVICE") 
MYSQL_URL_BOOK_SERVICE = os.getenv("MYSQL_URL_BOOK_SERVICE")
MYSQL_URL_REVIEW_SERVICE = os.getenv("MYSQL_URL_REVIEW_SERVICE")


engine_user_srevice = create_engine(MYSQL_URL_USER_SERVICE, echo=True)
engine_book_service = create_engine(MYSQL_URL_BOOK_SERVICE, echo=True)
engine_review_service = create_engine(MYSQL_URL_REVIEW_SERVICE, echo=True)


def get_session_user_service():
    with Session(engine_user_srevice) as session:
        yield session

def get_session_book_service():
    with Session(engine_book_service) as session:
        yield session

def get_session_review_service():
    with Session(engine_review_service) as session:
        yield session
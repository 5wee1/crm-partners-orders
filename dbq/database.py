from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from dbq.config import get_database_url

engine = create_engine(get_database_url(), echo=False)
SessionFactory = sessionmaker(bind=engine)
session = SessionFactory()

from dbq.models import Base
from dbq.fill_db import fill_db

def init_db():
    Base.metadata.create_all(engine)
    fill_db()


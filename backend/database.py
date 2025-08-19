from sqlalchemy.orm import declarative_base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SQLLITE_DB = "sqllite:///.test.db"
engine = create_engine(
    SQLLITE_DB
)

session = sessionmaker(bind = engine ,autoflush = False,autocommit = True)
Base = declarative_base(session)

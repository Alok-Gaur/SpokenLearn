from sqlmodel import Session, create_engine
from config import get_config


config = get_config()


engine = create_engine(config.DATABASE_URL, echo=False)

def get_db():
    with Session(engine) as session:
        yield session

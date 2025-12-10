from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
import os 
from dotenv import load_dotenv
from models.base import Base
from models.usuario import Usuario
from models.filme import Filme
from models.usuario_filme import UsuarioFilme


load_dotenv()

db_user = os.getenv("DB_USER")
db_password = os.getenv("DB_PASSWORD")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_name = os.getenv("DB_NAME")
sslmode = os.getenv("DB_SSLMODE")

engine = create_engine(f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}?sslmode={sslmode}")
Session = sessionmaker(bind=engine)
 
def criar_sessao():
    return Session()

def criar_tabelas():
    with engine.connect() as conn:
        conn.execute(text('CREATE SCHEMA IF NOT EXISTS "CINEVAULT";'))
        conn.commit()

    Base.metadata.create_all(engine)











































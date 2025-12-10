from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy import Column, Integer, String
from models.base import Base

class Usuario(Base):
    __tablename__ = "Usuario"
    __table_args__ = {"schema": "CINEVAULT"}

    id_usuario = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False, unique=True)
    senha = Column(String(255), nullable=False )

    favoritos = relationship("UsuarioFilme", back_populates="usuario")

    def __init__(self, nome, email, senha):
        self.nome = nome 
        self.email = email 
        self.senha = senha 
        

    def __str__(self):
        return f"ID: {self.id_usuario} \nNome: {self.nome} \nEmail:{self.email}"


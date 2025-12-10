from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy import String, Date, Integer, DECIMAL, Column
from models.base import Base


class Filme(Base):
    __tablename__ = "Filme"
    __table_args__ = {"schema": "CINEVAULT"} 

    id_filme = Column(Integer, primary_key=True, autoincrement=False)
    titulo = Column(String(255), nullable=True)
    data_lancamento = Column(Date, nullable=True)
    popularidade = Column(DECIMAL(10,3), nullable=True)
    
    favoritado_por = relationship("UsuarioFilme", back_populates="filme")
    def __str__(self):
        return f"ID: {self.id_filme}\nTitulo: {self.titulo}\nData de lançamento: {self.data_lancamento}\nPopularidade: {self.popularidade}"
    

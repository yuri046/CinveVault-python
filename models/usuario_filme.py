from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy import Integer, Column, ForeignKey
from models.base import Base

class UsuarioFilme(Base):
    __tablename__= "Usuario_filme"
    __table_args__ = {"schema":"CINEVAULT"}

    xid_usuario = Column(Integer, ForeignKey("CINEVAULT.Usuario.id_usuario"), primary_key=True)
    xid_filme = Column(Integer, ForeignKey("CINEVAULT.Filme.id_filme"), primary_key=True)

    usuario = relationship("Usuario", back_populates="favoritos")
    filme = relationship("Filme", back_populates="favoritado_por")
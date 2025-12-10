from models.usuario import Usuario
from models.filme import Filme
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from db.conexao import criar_sessao
from models.usuario_filme import UsuarioFilme


def busca_usuario(email: str, session):
    if email is None:
        print("Usuario não cadastrado")
        return None
    try:
        consulta = select(Usuario).where(Usuario.email == email)
        return session.execute(consulta).scalar_one_or_none()
    except SQLAlchemyError as e:
        print("Erro ao acessar o banco:", e)
        return None
    
def lista_filmes_favoritos(usuario: Usuario):
    session = criar_sessao()

    try:
        consulta = (
            select(Filme)
            .join(UsuarioFilme, Filme.id_filme == UsuarioFilme.xid_filme)
            .where(UsuarioFilme.xid_usuario == usuario.id_usuario)
        )

        filmes = session.execute(consulta).scalars().all()

        if not filmes:
            print("Você ainda não favoritou nenhum filme.")
            return []

        return filmes

    except SQLAlchemyError as e:
        print("Erro ao acessar o banco: ", e)
        return None

    finally:
        session.close()

def buscar_filme(titulo: str, session):
    if not titulo:
        print("Digite um titulo válido")
    try:    
        consulta = select(Filme).where(Filme.titulo == titulo)
        return session.execute(consulta).scalars().first()
    except SQLAlchemyError as e:
        print("Erro ao acessar o banco:", e)
        return None
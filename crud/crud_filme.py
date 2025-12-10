from models.filme import Filme
from models.usuario import Usuario
from models.usuario_filme import UsuarioFilme
from db.conexao import criar_sessao
from sqlalchemy.exc import SQLAlchemyError
from db.consultas import buscar_filme

def adicionar_favorito(filme: Filme, usuario: Usuario):
    session = criar_sessao()
    try:
        if filme is None:
            return None

        filme_existente = session.query(Filme).filter_by(id_filme=filme.id_filme).first()   

        if filme_existente is None:
            session.merge(filme)
            session.flush()
            filme_existente = filme

        favorito_existente = (
            session.query(UsuarioFilme)
            .filter_by(
                xid_usuario=usuario.id_usuario,
                xid_filme=filme_existente.id_filme
            )
            .first()
        )

        if favorito_existente:
            print("Filme já estava favoritado.")
            return

        usuario_filme = UsuarioFilme(xid_usuario=usuario.id_usuario, xid_filme=filme_existente.id_filme) 
        session.add(usuario_filme)
        session.commit()

    except SQLAlchemyError as e:
        print("Erro ao adicionar filme a lista de favoritos: ", e)
        session.rollback()
    finally:
        session.close()

def remover_favorito(filme: Filme, usuario: Usuario):
    session = criar_sessao()
    try:
        if filme is None:
            return None
        
        filme_favorito = (
            session.query(UsuarioFilme)
            .filter(
                UsuarioFilme.xid_usuario == usuario.id_usuario,
                UsuarioFilme.xid_filme == filme.id_filme
            )
            .first()
        )

        if filme_favorito:
            session.delete(filme_favorito)
            session.commit()
            return True
    except Exception as e:
        session.rollback()
        print("Erro ao remover favorito:", e)
        return False

    finally:
        session.close()

        



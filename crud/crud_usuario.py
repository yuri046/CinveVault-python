from db.conexao import criar_sessao
from db.consultas import busca_usuario
from models.usuario import Usuario
from forms.formulario import formulario_cadastro

def cadastrar_usuario():
    usuario = formulario_cadastro()
    session = criar_sessao()
    try:
        usuario_existente = busca_usuario(usuario.email, session)
        if usuario_existente:
            print("Usuario ja esta cadastrado")
            return 
            
        session.add(usuario)
        session.commit()

        print("Usuario cadastrado com sucesso")
    except Exception as e:
        session.rollback()
        print("Erro ao cadastrar usuario: ", e)
    finally:    
        session.close()
  
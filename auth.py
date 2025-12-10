from db.conexao import criar_sessao
from db.consultas import busca_usuario
from forms.formulario import formulario_login
from utils.hash_senha import autentica_senha
from models.usuario import Usuario

def login():
    dados = formulario_login()
    session = criar_sessao()

    try:
        usuario: Usuario = busca_usuario(dados["email"], session)

        if not usuario:
            print("Usuario não encontrado")
            exit()

        if autentica_senha(dados["senha"], usuario):
            print("Login realizado com sucesso!")
            return usuario
        else:
            print("Login inválido")
            return None
    except Exception as e:
        print("Erro ao conectar-se ao banco: ",e)
    finally:
        session.close()
    

    

    
        


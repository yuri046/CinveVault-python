from models.usuario import Usuario
from utils.string_utils import verifica_email, verifica_senha
from utils.hash_senha import gera_hash

def formulario_cadastro():
    while True:
        nome = input("Digite o seu nome: ").strip()

        while True:
            email = input("Digite seu email: ").strip()
            if verifica_email(email):
                break
    
            print("Digite um email válido ex(usuario@hotmail.com)")

        while True:
            senha = input("Digite uma senha de até 10 caracteres: ").strip()
            if verifica_senha(senha):
                break
            print("A senha deve ter no máximo 10 caracteres")
        
        senha_hash = gera_hash(senha)
        novo_usuario = Usuario(nome, email, senha_hash)

        print("\nUsuário criado com sucesso!")
        print(f"Nome : {novo_usuario.nome}")
        print(f"Email: {novo_usuario.email}\n")

        return novo_usuario

        
def formulario_login():
    while True:
            email = input("Digite seu email: ").strip()
            if verifica_email(email):
                break
    
            print("Digite um email válido ex(usuario@hotmail.com)")
    
    while True:
            senha = input("Digite uma senha de até 10 caracteres: ").strip()
            if verifica_senha(senha):
                break
            print("A senha deve ter no máximo 10 caracteres")

    return {"email":email, "senha":senha}
    
        
            

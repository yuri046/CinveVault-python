from bcrypt import gensalt, hashpw, checkpw
from models.usuario import Usuario

def converte_em_bytes(senha: str):
    return senha.encode("utf-8")

def gera_hash(senha: str) -> str:
    senha_bytes = converte_em_bytes(senha)
    salt = gensalt()
    senha_hash = hashpw(senha_bytes, salt)
    return senha_hash.decode("utf-8")

def autentica_senha(senha: str, usuario: Usuario) -> bool:
    hash_str: str = usuario.senha
    senha_bytes = converte_em_bytes(senha)
    hash_bytes = hash_str.encode("utf-8")
    return checkpw(senha_bytes, hash_bytes)

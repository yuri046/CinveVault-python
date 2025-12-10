import re

def verifica_email(email:str) -> bool:
    padrao = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(padrao, email) is not None

def verifica_senha(senha: str):
    if len(senha) <= 10:
        return True 
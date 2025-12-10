import requests
from dotenv import load_dotenv
import os 

load_dotenv()
TOKEN = os.getenv("TOKEN_API")

def busca_filme_api(titulo: str):
    if titulo is None or titulo.strip() == "":
        return "Titulo inválido"
    
    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        "query": titulo,
        "include_adult": False,
        "language": "pt-BR",
        "page": 1
    }

    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {TOKEN}"
}
    try:
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        return response.json() 
    except requests.exceptions.HTTPError as e:
        return {"erro_http": str(e), "status": response.status_code}
    
    

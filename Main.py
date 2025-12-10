import pandas as pd
from auth import login
from crud.crud_usuario import cadastrar_usuario
from models.usuario import Usuario
from models.filme import Filme
from api.api import busca_filme_api
import pandas as pd
from db.consultas import lista_filmes_favoritos
from crud.crud_filme import adicionar_favorito, remover_favorito
from db.conexao import criar_tabelas

def iniciar_sistema():

    criar_tabelas()
    while True:
        print('''
============= Menu =============
1. Login
2. Cadastrar
3. Fechar sistema
''')
        opcao = input("Digite uma opção (1-3): ")

        match opcao:
            case "1":
                usuario = login() 
                sistema_usuario(usuario)   
                continue            
            case "2":
                cadastrar_usuario()
                continue
            case "3":
                print("Fechando sistema....")
                break


def sistema_usuario(usuario: Usuario):
    while True:
        print(f'''
Bem vindo, {usuario.nome}
========= Menu usuario ========
1. Buscar filme
2. Listar filmes favoritos
3. Remover da lista de favoritos
4. Sair''')
        
        opcao = input("Digite uma opção (1-3): ")
        match opcao:
            case "1":
                titulo = input("Digite o nome do filme que deseja procurar: ")
                filmes = busca_filme_api(titulo)
                df_filmes = pd.DataFrame(filmes["results"])[["id", "title", "release_date", "popularity"]]
                print(df_filmes)

                id_favorito = int(input("Digite o id do filme que deseja adicionar a sua lista de favoritos: "))
                linha_filme = df_filmes[df_filmes["id"] == id_favorito].iloc[0]
                filme = Filme(
                id_filme = int(linha_filme["id"]),
                titulo = str(linha_filme["title"]),
                data_lancamento = linha_filme["release_date"],
                popularidade = float(linha_filme["popularity"])
                )
                adicionar_favorito(filme, usuario)
                continue
            case "2":
                filmes = lista_filmes_favoritos(usuario)
                print("\n========== Lista de filmes favoritos ==========")
                for filme in filmes:
                    print(f"{filme}\n")
                continue
            case "3":
                id_filme = int(input("Digite o ID do filme que deseja retirar da lista de favoritos: "))
                filmes = lista_filmes_favoritos(usuario)
                filme = next((f for f in filmes if f.id_filme == id_filme), None)
                if filme is None:
                        print("Nenhum filme com esse ID na sua lista de favoritos!")
                else:
                        remover_favorito(filme, usuario)
            case "4":
                print("Saindo....")
                break
                
iniciar_sistema()
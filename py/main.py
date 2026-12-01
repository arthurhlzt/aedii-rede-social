# padrão aedlib 2.6
import aedlib
from datetime import date
from usuarios import social_preparar_usuarios
from grafo import GrafoSocial
from arvore_posts import ArvoreAVLSocial


# uso a hash para encontrar o usuário sem percorrer todos os registros
def social_mostrar_usuario(tabela, nome_usuario):
    usuario = tabela.social_buscar(nome_usuario)
    if usuario is None:
        print("Usuário não encontrado.")
        return

    print(f"Usuário: {usuario.usuario}")
    print(f"Nome: {usuario.nome}")
    print(f"Data de cadastro: {usuario.data_cadastro}")
    print(f"Seguindo: {usuario.seguindo}")
    print(f"Seguidores: {usuario.seguidores}")
    print(f"Posts publicados: {usuario.posts}")


# confiro o usuário e a quantidade antes de pedir as sugestões
def social_mostrar_sugestoes(tabela, grafo, nome_usuario, quantidade):
    usuario = tabela.social_buscar(nome_usuario)
    if usuario is None:
        print("Usuário não encontrado.")
        return
    try:
        k = int(quantidade)
    except ValueError:
        print("Informe uma quantidade inteira maior que zero.")
        return
    if k <= 0:
        print("Informe uma quantidade inteira maior que zero.")
        return

    sugestoes = grafo.social_sugerir(usuario.id, k)
    if not sugestoes:
        print("Nenhuma sugestão para este usuário.")
        return
    print(f"Sugestões para {usuario.usuario}:")
    for sugerido, contagem in sugestoes:
        print(f"{sugerido.usuario} - conexões em comum: {contagem}")


def social_mostrar_comunidades(grafo):
    tamanhos, isolados = grafo.social_comunidades()
    print(f"Comunidades encontradas: {len(tamanhos)}")
    for indice in range(len(tamanhos)):
        print(f"Comunidade {indice + 1}: {tamanhos[indice]} usuário(s)")
    print(f"Usuários isolados: {isolados}")


# confiro as datas antes de consultar a árvore
def social_mostrar_periodo(arvore, inicio, fim):
    try:
        if date.fromisoformat(inicio).isoformat() != inicio or date.fromisoformat(fim).isoformat() != fim:
            raise ValueError
    except ValueError:
        print("Informe datas válidas no formato AAAA-MM-DD.")
        return
    if inicio > fim:
        print("A data inicial deve vir antes ou ser igual à final.")
        return

    encontrados = arvore.social_posts_no_periodo(inicio, fim)
    for post in encontrados:
        print(f"Post {post[0]} | {post[2]} | autor: {post[1]} | curtidas: {post[3]}")
        print(post[4])
    print(f"Posts encontrados: {len(encontrados)}")


# carrego os dados uma vez para reaproveitar nas consultas do menu
def social_main():
    usuarios, seguidores, posts = aedlib.social_carregar_dados()
    tabela = social_preparar_usuarios(usuarios, seguidores, posts)
    grafo = GrafoSocial(usuarios, seguidores, tabela)
    arvore = ArvoreAVLSocial()
    for post in posts:
        arvore.social_guardar_post(post)

    print(f"Usuários carregados: {len(usuarios)}")
    print(f"Conexões carregadas: {len(seguidores)}")
    print(f"Posts carregados: {len(posts)}")

    while True:
        print("\n1 - buscar usuário")
        print("2 - sugerir pessoas para seguir")
        print("3 - mostrar comunidades")
        print("4 - buscar posts por período")
        print("0 - sair")
        try:
            opcao = input("Opção: ").strip()
            if opcao == "0":
                break
            if opcao == "1":
                nome_usuario = input("Usuário (com @): ").strip()
                social_mostrar_usuario(tabela, nome_usuario)
            elif opcao == "2":
                nome_usuario = input("Usuário (com @): ").strip()
                quantidade = input("Quantas sugestões? ").strip()
                social_mostrar_sugestoes(tabela, grafo, nome_usuario, quantidade)
            elif opcao == "3":
                social_mostrar_comunidades(grafo)
            elif opcao == "4":
                inicio = input("Data inicial (AAAA-MM-DD): ").strip()
                fim = input("Data final (AAAA-MM-DD): ").strip()
                social_mostrar_periodo(arvore, inicio, fim)
            else:
                print("Opção inválida.")
        except EOFError:
            break


if __name__ == "__main__":
    social_main()

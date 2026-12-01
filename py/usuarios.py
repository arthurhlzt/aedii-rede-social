# padrão aedlib 2.6
from tabela_hash import TabelaDispersaSocial


class UsuarioSocial:
    """[SOCIAL-26] guardo os dados e as contagens de cada usuário"""

    # uso os campos da linha do CSV para montar o usuário
    def __init__(self, linha):
        self.id = int(linha[0])
        self.usuario = linha[1]
        self.nome = linha[2]
        self.data_cadastro = linha[3]
        self.seguindo = 0
        self.seguidores = 0
        self.posts = 0


# preparo as contagens e devolvo a tabela de busca por @usuario
def social_preparar_usuarios(usuarios, seguidores, posts):
    tabela = TabelaDispersaSocial()
    maior_id = 0
    for linha in usuarios:
        if int(linha[0]) > maior_id:
            maior_id = int(linha[0])

    # uso o id como índice porque conexões e posts trazem esse número
    por_id = [None] * (maior_id + 1)
    for linha in usuarios:
        usuario = UsuarioSocial(linha)
        por_id[usuario.id] = usuario
        tabela.social_inserir(usuario.usuario, usuario)

    # mantenho o mesmo registro na lista e na hash para não duplicar as contagens
    for linha in seguidores:
        seguidor = por_id[int(linha[0])]
        seguido = por_id[int(linha[1])]
        seguidor.seguindo += 1
        seguido.seguidores += 1

    for linha in posts:
        autor = por_id[int(linha[1])]
        autor.posts += 1

    return tabela

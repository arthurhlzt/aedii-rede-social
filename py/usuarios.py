# padrão aedlib 2.6
from tabela_hash import TabelaDispersaSocial


class UsuarioSocial:
    """[SOCIAL-26] dados de cadastro e contagens do usuário"""

    # campos na mesma ordem do CSV de usuários
    def __init__(self, linha):
        self.id = int(linha[0])
        self.usuario = linha[1]
        self.nome = linha[2]
        self.data_cadastro = linha[3]
        self.seguindo = 0
        self.seguidores = 0
        self.posts = 0


# prepara as contagens e retorna a tabela de busca por @usuario
def social_preparar_usuarios(usuarios, seguidores, posts):
    tabela = TabelaDispersaSocial()
    maior_id = 0
    for linha in usuarios:
        if int(linha[0]) > maior_id:
            maior_id = int(linha[0])

    # conexões e posts identificam o usuário pelo id
    por_id = [None] * (maior_id + 1)
    for linha in usuarios:
        usuario = UsuarioSocial(linha)
        por_id[usuario.id] = usuario
        tabela.social_inserir(usuario.usuario, usuario)

    # lista e hash apontam para o mesmo registro
    for linha in seguidores:
        seguidor = por_id[int(linha[0])]
        seguido = por_id[int(linha[1])]
        seguidor.seguindo += 1
        seguido.seguidores += 1

    for linha in posts:
        autor = por_id[int(linha[1])]
        autor.posts += 1

    return tabela

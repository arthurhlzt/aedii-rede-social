# padrão aedlib 2.6
from heap import MonteSocial


def social_retirar_primeiros(heap, quantidade):
    """[SOCIAL-26] retorna até a quantidade pedida, parando se a heap esvaziar"""
    escolhidos = []
    while len(escolhidos) < quantidade:
        item = heap.social_remover()
        if item is None:
            break
        escolhidos.append(item[2])
    return escolhidos


def social_mais_seguidos(usuarios, quantidade):
    """[SOCIAL-26] seleciona os mais seguidos a partir da lista de usuários por id"""
    if quantidade <= 0:
        raise ValueError("Informe uma quantidade maior que zero.")
    heap = MonteSocial()
    for usuario in usuarios:
        if usuario is not None:
            # desempate pelo nome de usuário
            heap.social_inserir(usuario, usuario.seguidores, usuario.usuario)
    return social_retirar_primeiros(heap, quantidade)


def social_mais_curtidos(posts, quantidade):
    """[SOCIAL-26] seleciona os posts com mais curtidas"""
    if quantidade <= 0:
        raise ValueError("Informe uma quantidade maior que zero.")
    heap = MonteSocial()
    for post in posts:
        # comparação numérica das curtidas, com desempate pelo menor id
        heap.social_inserir(post, int(post[3]), int(post[0]))
    return social_retirar_primeiros(heap, quantidade)

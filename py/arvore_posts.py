# padrão aedlib 2.6


class NoArvoreSocial:
    """[SOCIAL-26] posts da mesma data agrupados em um nó"""

    def __init__(self, post):
        self.data = post[2]
        self.posts = [post]
        self.esq = None
        self.dir = None
        self.altura = 1


class ArvoreAVLSocial:
    """[SOCIAL-26] árvore AVL de posts, organizada por data"""

    def __init__(self):
        self.raiz = None

    # ramo vazio tem altura zero
    def social_altura(self, no):
        if no is None:
            return 0
        return no.altura

    def social_recontar_altura(self, no):
        no.altura = 1 + max(self.social_altura(no.esq), self.social_altura(no.dir))

    # o filho esquerdo sobe, preservando seu ramo direito no nó antigo
    def social_girar_direita(self, no):
        topo = no.esq
        no.esq = topo.dir
        topo.dir = no
        self.social_recontar_altura(no)
        self.social_recontar_altura(topo)
        return topo

    # o filho direito sobe, preservando seu ramo esquerdo no nó antigo
    def social_girar_esquerda(self, no):
        topo = no.dir
        no.dir = topo.esq
        topo.esq = no
        self.social_recontar_altura(no)
        self.social_recontar_altura(topo)
        return topo

    # a inserção pode mudar a raiz após uma rotação
    def social_guardar_post(self, post):
        self.raiz = self.social_encaixar(self.raiz, post)

    # alturas e balanceamento ajustados na volta da recursão
    def social_encaixar(self, no, post):
        if no is None:
            return NoArvoreSocial(post)
        if post[2] == no.data:
            no.posts.append(post)
            return no
        if post[2] < no.data:
            no.esq = self.social_encaixar(no.esq, post)
        else:
            no.dir = self.social_encaixar(no.dir, post)

        self.social_recontar_altura(no)
        diferenca = self.social_altura(no.esq) - self.social_altura(no.dir)
        if diferenca > 1:
            # no caso LR, o filho gira primeiro para a esquerda
            if post[2] > no.esq.data:
                no.esq = self.social_girar_esquerda(no.esq)
            return self.social_girar_direita(no)
        if diferenca < -1:
            # no caso RL, o filho gira primeiro para a direita
            if post[2] < no.dir.data:
                no.dir = self.social_girar_direita(no.dir)
            return self.social_girar_esquerda(no)
        return no

    # consulta entre datas AAAA-MM-DD, com retorno em ordem cronológica
    def social_posts_no_periodo(self, inicio, fim):
        if inicio > fim:
            raise ValueError("A data inicial deve vir antes ou ser igual à final.")
        encontrados = []
        self.social_percorrer_periodo(self.raiz, inicio, fim, encontrados)
        return encontrados

    # ignora os ramos fora do período
    def social_percorrer_periodo(self, no, inicio, fim, encontrados):
        if no is None:
            return
        if inicio < no.data:
            self.social_percorrer_periodo(no.esq, inicio, fim, encontrados)
        if inicio <= no.data <= fim:
            for post in no.posts:
                encontrados.append(post)
        if no.data < fim:
            self.social_percorrer_periodo(no.dir, inicio, fim, encontrados)

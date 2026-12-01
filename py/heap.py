# padrão aedlib 2.6


class MonteSocial:
    """[SOCIAL-26] uso uma heap de máximo para retirar a maior pontuação primeiro"""

    def __init__(self):
        self.itens = []

    # uso a menor chave para desempatar as pontuações
    def social_tem_prioridade(self, a, b):
        if a[0] != b[0]:
            return a[0] > b[0]
        return a[1] < b[1]

    # guardo pontuação, chave de desempate e valor juntos
    def social_inserir(self, valor, pontuacao, chave):
        self.itens.append([pontuacao, chave, valor])
        posicao = len(self.itens) - 1
        # subo o item enquanto ele tiver prioridade sobre o pai
        while posicao > 0:
            pai = (posicao - 1) // 2
            if not self.social_tem_prioridade(self.itens[posicao], self.itens[pai]):
                break
            self.itens[posicao], self.itens[pai] = self.itens[pai], self.itens[posicao]
            posicao = pai

    # retiro o primeiro item e devolvo None se não houver nenhum
    def social_remover(self):
        if not self.itens:
            return None

        primeiro = self.itens[0]
        ultimo = self.itens.pop()
        if self.itens:
            self.itens[0] = ultimo
            posicao = 0
            # desço pelo filho de maior prioridade para reorganizar a heap
            while True:
                esquerda = 2 * posicao + 1
                direita = esquerda + 1
                maior = posicao
                if esquerda < len(self.itens) and self.social_tem_prioridade(self.itens[esquerda], self.itens[maior]):
                    maior = esquerda
                if direita < len(self.itens) and self.social_tem_prioridade(self.itens[direita], self.itens[maior]):
                    maior = direita
                if maior == posicao:
                    break
                self.itens[posicao], self.itens[maior] = self.itens[maior], self.itens[posicao]
                posicao = maior
        return primeiro

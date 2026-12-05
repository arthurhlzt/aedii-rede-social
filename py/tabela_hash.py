# padrão aedlib 2.6
# padrão indicado na aedlib e discutido em aula


class TabelaDispersaSocial:
    """[SOCIAL-26] tabela hash com listas para tratar colisões"""

    def __init__(self, tamanho=2003):
        if not isinstance(tamanho, int) or isinstance(tamanho, bool) or tamanho <= 0:
            raise ValueError("O tamanho da tabela deve ser um inteiro positivo.")
        self.tamanho = tamanho
        self.posicoes = []
        for _ in range(tamanho):
            self.posicoes.append([])

    # referência: Algorithms, Robert Sedgewick e Kevin Wayne
    def social_calcular_indice(self, chave):
        indice = 0
        for caractere in chave:
            # multiplicador 80 escolhido após comparação com os dados do projeto
            indice = (indice * 80 + ord(caractere)) % self.tamanho
        return indice

    # chave existente tem o valor atualizado, sem duplicar o registro
    def social_inserir(self, chave, valor):
        indice = self.social_calcular_indice(chave)
        for par in self.posicoes[indice]:
            if par[0] == chave:
                par[1] = valor
                return
        self.posicoes[indice].append([chave, valor])

    # retorna None quando a chave não existe
    def social_buscar(self, chave):
        indice = self.social_calcular_indice(chave)
        for par in self.posicoes[indice]:
            # colisões podem colocar nomes diferentes na mesma posição
            if par[0] == chave:
                return par[1]
        return None

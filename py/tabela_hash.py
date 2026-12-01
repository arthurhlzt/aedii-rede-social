# padrão aedlib 2.6
# sigo o padrão indicado na aedlib e discutido em aula


class TabelaDispersaSocial:
    """[SOCIAL-26] uso listas para guardar as colisões da tabela"""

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
            # optei pelo 80 após a comparação com outros multiplicadores nestes arquivos
            indice = (indice * 80 + ord(caractere)) % self.tamanho
        return indice

    # atualizo o valor se a chave já existir, sem criar outro registro
    def social_inserir(self, chave, valor):
        indice = self.social_calcular_indice(chave)
        for par in self.posicoes[indice]:
            if par[0] == chave:
                par[1] = valor
                return
        self.posicoes[indice].append([chave, valor])

    # devolvo None quando não encontro a chave
    def social_buscar(self, chave):
        indice = self.social_calcular_indice(chave)
        for par in self.posicoes[indice]:
            # confiro a chave completa porque o índice pode ser igual para nomes diferentes
            if par[0] == chave:
                return par[1]
        return None

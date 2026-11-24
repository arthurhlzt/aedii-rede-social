# padrão aedlib 2.6
# segue o padrão indicado nos comentários da aedlib e discutido em aula


class TabelaDispersaSocial:
    """[SOCIAL-26] guarda os registros em listas para tratar colisões"""

    # cria uma lista separada para cada posição
    def __init__(self, tamanho=2003):
        if not isinstance(tamanho, int) or isinstance(tamanho, bool) or tamanho <= 0:
            raise ValueError("O tamanho da tabela deve ser um inteiro positivo.")
        self.tamanho = tamanho
        self.posicoes = []
        for _ in range(tamanho):
            self.posicoes.append([])

    # calcula a posição a partir dos caracteres da chave
    # referência: Algorithms, Robert Sedgewick e Kevin Wayne
    def social_calcular_indice(self, chave):
        indice = 0
        for caractere in chave:
            # testado com alguns outros multiplicadores, e optado o 80 para estes arquivos
            indice = (indice * 80 + ord(caractere)) % self.tamanho
        return indice

    # guarda o registro ou atualiza o valor se a chave já existe
    def social_inserir(self, chave, valor):
        indice = self.social_calcular_indice(chave)
        for par in self.posicoes[indice]:
            if par[0] == chave:
                par[1] = valor
                return
        self.posicoes[indice].append([chave, valor])

    # retorna o registro encontrado ou None
    def social_buscar(self, chave):
        indice = self.social_calcular_indice(chave)
        for par in self.posicoes[indice]:
            # ter o mesmo índice não significa ser o mesmo usuário
            if par[0] == chave:
                return par[1]
        return None

# padrão aedlib 2.6
from heap import MonteSocial


class GrafoSocial:
    """[SOCIAL-26] guardo as conexões usadas nas sugestões e comunidades"""

    # reaproveito os registros da tabela hash
    def __init__(self, usuarios, seguidores, tabela):
        maior_id = 0
        for linha in usuarios:
            if int(linha[0]) > maior_id:
                maior_id = int(linha[0])
        self.usuarios = [None] * (maior_id + 1)
        self.seguindo = []
        self.vizinhos = []
        for _ in range(maior_id + 1):
            self.seguindo.append([])
            self.vizinhos.append([])

        for linha in usuarios:
            self.usuarios[int(linha[0])] = tabela.social_buscar(linha[1])
        for linha in seguidores:
            seguidor = int(linha[0])
            seguido = int(linha[1])
            self.seguindo[seguidor].append(seguido)
            # para comunidades, guardo a ligação nos dois sentidos
            self.vizinhos[seguidor].append(seguido)
            self.vizinhos[seguido].append(seguidor)

    # devolvo até k pares [usuário, conexões em comum], do maior para o menor
    def social_sugerir(self, usuario_id, k):
        if k <= 0:
            raise ValueError("Informe uma quantidade maior que zero.")

        bloqueados = [False] * len(self.usuarios)
        contagens = [0] * len(self.usuarios)
        bloqueados[usuario_id] = True
        for seguido in self.seguindo[usuario_id]:
            bloqueados[seguido] = True

        # conto uma conexão por pessoa seguida que também segue o candidato
        for seguido in self.seguindo[usuario_id]:
            for candidato in self.seguindo[seguido]:
                if not bloqueados[candidato]:
                    contagens[candidato] += 1

        heap = MonteSocial()
        for candidato in range(len(contagens)):
            if contagens[candidato] > 0:
                usuario = self.usuarios[candidato]
                heap.social_inserir(usuario, contagens[candidato], usuario.usuario)

        sugestoes = []
        while len(sugestoes) < k:
            item = heap.social_remover()
            if item is None:
                break
            sugestoes.append([item[2], item[0]])
        return sugestoes

    # devolvo os tamanhos do maior para o menor e o total de isolados
    def social_comunidades(self):
        visitados = [False] * len(self.usuarios)
        heap = MonteSocial()
        isolados = 0

        for inicio in range(len(self.usuarios)):
            if self.usuarios[inicio] is None or visitados[inicio]:
                continue
            if not self.vizinhos[inicio]:
                isolados += 1

            pilha = [inicio]
            visitados[inicio] = True
            tamanho = 0
            while pilha:
                atual = pilha.pop()
                tamanho += 1
                for vizinho in self.vizinhos[atual]:
                    if not visitados[vizinho]:
                        # marco na entrada da pilha para não contar o usuário duas vezes
                        visitados[vizinho] = True
                        pilha.append(vizinho)
            heap.social_inserir(tamanho, tamanho, inicio)

        tamanhos = []
        while True:
            item = heap.social_remover()
            if item is None:
                break
            tamanhos.append(item[2])
        return tamanhos, isolados

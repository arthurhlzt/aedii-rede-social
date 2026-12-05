Arthur Holz Leite

# Rede social

## Primeira parte: tabela hash

A tabela está em `py/tabela_hash.py`. Ela guarda uma chave e um registro.
A busca usa o `@usuario` como chave. Se a chave já existir, o registro é
atualizado. Se a busca não encontrar o usuário, retorna `None`.

Para escolher a posição, o cálculo percorre o nome, multiplica o resultado
anterior por 80 e soma o código de cada caractere. Depois usa o resto da
divisão pelo tamanho da tabela. Assim, a ordem das letras também conta.
Foram comparados alguns multiplicadores com os mesmos 2.000 usuários e
2.003 posições. O 80 ficou com 714 inserções em posições já ocupadas,
contra 765 com o 31. Foi escolhido por apresentar uma boa distribuição
nesses dados, embora não tenha sido o melhor em todas as medidas.
Isso não garante o mesmo resultado com outros nomes.

A tabela tem 2.003 posições, um número primo próximo dos 2.000 usuários.
Quando dois nomes caem na mesma posição, ficam em uma lista. A busca
confere o nome completo nessa lista antes de devolver o registro.

Com nomes curtos e listas pequenas, esperamos buscas próximas de O(1).
No pior caso, todos os usuários podem cair na mesma lista e a busca vira
O(n). O cálculo do índice também percorre as letras do nome: O(L), sendo
L o tamanho da chave. A tabela ainda tem tamanho fixo.

Referência: Sedgewick e Wayne, *Algorithms*, 4ª edição,
[seção 3.4 - Hash Tables](https://algs4.cs.princeton.edu/34hash/).
A referência explica o cálculo para strings e o encadeamento; a escolha
do 80 veio da comparação com os dados do projeto.

## O que foi conferido

As verificações separadas conseguiram buscar os 2.000 usuários. Também
passaram os casos de usuário inexistente, tabela vazia, colisões e
atualização de uma chave. Com o 80, a maior lista ficou com 6 registros,
e as buscas fizeram em média 1,4765 comparações de nomes, sem contar o
cálculo do índice.
Não foram adicionados testes ao código.

## Busca de usuários no menu

O `py/usuarios.py` cria um registro para cada usuário, com os dados de
cadastro e três contadores: seguindo, seguidores e posts. Esses contadores
começam em zero.

Durante o carregamento, uma lista permite acessar o usuário pelo id.
Para cada conexão, aumentamos o contador de quem segue e de quem é seguido.
Para cada post, aumentamos o contador do autor. A lista e a hash apontam
para o mesmo registro, então a busca já encontra as contagens prontas.

Essa lista funciona bem com os ids pequenos dos arquivos. Seu tamanho
acompanha o maior id, e o carregamento considera que as conexões e posts
apontam para usuários existentes.

O `py/main.py` carrega os dados, prepara a tabela e mostra o menu.
A opção `1` busca o nome com `@`; a opção `0` encerra. Se o nome não
existir, aparece “Usuário não encontrado.”

As contagens percorrem conexões e posts uma vez, com custo O(c + p),
sendo c o número de conexões e p o de posts. Depois disso, cada consulta
usa apenas a hash e os contadores, sem percorrer esses arquivos novamente.
O custo da consulta continua sendo o da busca na tabela, explicado acima.

Na conferência separada, os dados e as três contagens dos 2.000 usuários
bateram com os CSVs. Para `@henrique_nascimento`, o resultado foi:

```text
Usuário: @henrique_nascimento
Nome: Henrique Nascimento
Data de cadastro: 2022-10-26
Seguindo: 10
Seguidores: 12
Posts publicados: 8
```

Também foram conferidos usuário inexistente, opção inválida, entrada vazia,
saída do menu e usuário sem conexões nem posts. Por exemplo,
`@joao_ferreira` tem os três contadores zerados. Essas verificações foram
executadas fora do código do projeto; a revisão manual ainda será feita.

## Segunda parte: sugestões

O `py/grafo.py` guarda uma lista de quem cada usuário segue. Por exemplo,
se A segue B e B segue C, C pode aparecer como sugestão para A. O próprio
A e as pessoas que ele já segue ficam de fora.

Percorremos as listas das pessoas seguidas e contamos quantas delas seguem
cada candidato. Se duas pessoas seguidas apontam para C, ele recebe 2 pontos.
Os arquivos fornecidos não têm conexões repetidas, e o carregamento usa
cada linha como uma ligação dirigida.

O `py/heap.py` implementa uma heap de máximo. Ela guarda os candidatos com
suas pontuações, deixando o maior na raiz. Ao retirar a raiz, o último item
ocupa seu lugar e desce até a heap ficar organizada novamente.
Na inserção, o item sobe enquanto tiver prioridade sobre o pai.

Retiramos até a quantidade pedida. Se houver menos candidatos, mostramos
os que existem. Em empate, usamos a ordem alfabética do `@usuario`.
A heap de máximo foi escolhida porque permite pegar primeiro a maior
pontuação. Nesta versão, todos os candidatos entram nela.

A sugestão usa listas auxiliares do tamanho do maior id mais um. Chamando
esse tamanho de m, de t o total de ligações percorridas nas listas das
pessoas seguidas e de c o número de candidatos, o custo é
O(m + t + c log(c + 1) + r log(c + 1)). Aqui r é a quantidade devolvida,
limitada pelo pedido e pelo número de candidatos. As inserções e retiradas
da heap explicam os termos com log. O espaço auxiliar é O(m + c).

### Conferência das sugestões

As sugestões dos 2.000 usuários foram comparadas com um cálculo separado,
pedindo 1, 5 e 10.000 resultados. Também foram conferidos empates, usuário
isolado, usuário inexistente, quantidade inválida e uma rede pequena com
ciclo. A busca da opção 1 continuou funcionando.

Para `@henrique_nascimento`, pedindo 5 sugestões, a saída foi:

```text
@andre_martins2 - conexões em comum: 2
@beatriz_moreira3 - conexões em comum: 2
@eduarda_rocha5 - conexões em comum: 2
@mateus_pereira2 - conexões em comum: 2
@sofia_freitas - conexões em comum: 2
```

Para `@joao_ferreira`, a saída foi “Nenhuma sugestão para este usuário.”
As verificações ficaram fora do projeto. A revisão manual ainda será feita.

## Terceira parte: comunidades

A opção `3` mostra os grupos conectados, do maior para o menor, e quantos
usuários estão isolados. Aqui, se A segue B, a ligação vale nos dois sentidos.
Por isso, o grafo guarda outra lista de vizinhos para essa consulta. A lista
usada nas sugestões continua respeitando a direção de quem segue quem.

Usamos DFS com uma lista como pilha. Começamos em um usuário não visitado
e seguimos suas conexões até terminar o grupo. Cada usuário é marcado
quando entra na pilha, para não entrar de novo por outro caminho.
Depois procuramos o próximo usuário que ainda não foi visitado.

A DFS segue a ideia vista em aula, mas usa uma pilha em lista no lugar
das chamadas recursivas. Isso evita o limite de recursão em grupos grandes. Para mostrar os tamanhos
em ordem decrescente, reaproveitamos a heap de máximo. Um usuário isolado
conta como uma comunidade de tamanho 1 e também entra no total de isolados.

O percurso custa O(m + e), sendo m o tamanho da lista por id e e o número
de conexões. Ordenar os tamanhos com a heap acrescenta O(g log(g + 1)),
sendo g a quantidade de comunidades. O espaço auxiliar da consulta é O(m + g).

Nos arquivos do projeto, foram encontradas 76 comunidades e 58 usuários
isolados. Os três maiores grupos têm 930, 620 e 310 usuários. A soma dos
tamanhos deu 2.000, incluindo os isolados.

O resultado foi conferido com um cálculo separado. Também foram testados
base vazia, ciclos, ids com lacunas, ligações recíprocas e uma cadeia de
2.000 usuários. Repetir a consulta não mudou os resultados. A busca e as
sugestões continuaram funcionando. Os testes ficaram fora do projeto.

## Quarta parte: posts por período

O `py/arvore_posts.py` guarda os posts em uma AVL. Cada nó representa uma
data, com uma lista dos posts publicados naquele dia. Assim, datas
repetidas não precisam de novos nós.

A inserção usa recursão e atualiza as alturas na volta, como no exemplo
da aula de AVL. Se a diferença entre as alturas passa de 1, fazemos as
rotações necessárias: simples nos casos LL e RR, e duplas em LR e RL.
A árvore foi usada para manter a busca balanceada sem precisar deslocar
itens em uma lista ordenada a cada nova data.

A opção `4` pede duas datas. A consulta percorre esquerda, nó e direita,
mas só entra nos ramos que podem conter o período pedido. Isso entrega os
posts em ordem de data, incluindo os dois limites. Posts do mesmo dia
ficam na ordem em que foram carregados.

As datas usam `AAAA-MM-DD`, então a comparação de texto respeita a ordem
cronológica. O menu confere o formato e se a data existe usando `date`,
da biblioteca padrão do Python. Datas invertidas recebem uma mensagem.

Com d datas diferentes, inserir um post custa O(log(d + 1)), mais o custo
amortizado de acrescentar à lista quando a data já existe. A consulta custa
O(log(d + 1) + p), sendo p a quantidade de posts encontrados. O retorno
ocupa O(p), e a recursão usa O(log(d + 1)).

### Exemplos conferidos

| Início | Fim | Resultado |
|---|---|---|
| 2025-09-01 | 2025-09-01 | 23 posts |
| 1900-01-01 | 1900-12-31 | 0 posts |
| 2026-01-01 | 2025-01-01 | aviso de datas invertidas |

Também foram conferidas as quatro rotações, as alturas e a ordem dos
resultados. Os testes ficaram fora do projeto. A revisão manual ainda
será feita.

## Quinta parte: mais seguidores e mais curtidas

As opções `5` e `6` pedem quantos resultados queremos ver. O arquivo
`py/destaques.py` usa a heap que já estava no projeto para escolher os
usuários com mais seguidores ou os posts com mais curtidas.

Uso a heap de máximo porque a maior contagem sai primeiro. Em cada consulta,
coloco os registros nela e retiro a quantidade pedida. Se não houver mais
registros, paro. Assim, repetir uma consulta não apaga os dados carregados.

Nos usuários, o desempate é pelo `@usuario` em ordem alfabética. Nos posts,
é pelo menor id. A opção de posts mostra autor, data, curtidas e texto.
Reaproveito a lista de usuários por id que já está no grafo para encontrar
o nome do autor.

Para n registros, inserir um a um custa O(n log(n + 1)). Retirar r resultados
custa O(r log(n + 1)), com r limitado ao total disponível. A heap ocupa O(n).
Na lista de usuários também percorremos as posições por id, inclusive as
vazias. Mantive essa solução para reaproveitar a heap, sem outra estrutura.

### Exemplos conferidos

Pedindo 3 usuários, o resultado foi:

| Usuário | Seguidores |
|---|---:|
| @nicolas_mendes | 110 |
| @mariana_costa | 109 |
| @renata_pinto | 109 |

Pedindo 3 posts, os ids foram 7571, 17974 e 11454, com 2.988, 1.274 e
789 curtidas. Também foram conferidos pedidos maiores que o total e entradas
como `abc`, zero e números negativos. Quantidades inválidas recebem um aviso.
Os testes ficaram fora do projeto; a revisão manual ainda será feita.

Falta o ranking de engajamento.

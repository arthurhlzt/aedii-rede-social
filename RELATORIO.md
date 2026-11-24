Arthur Holz Leite

# Rede social

## Primeira parte: tabela hash

A tabela está em `py/tabela_hash.py`. Ela guarda uma chave e um registro.
Vamos usar o `@usuario` como chave. Se a chave já existir, o registro é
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

Ainda falta integrar a tabela ao `main.py`, completar o comando `BUSCAR`
e fazer os testes manuais da interface. As outras partes não começaram.

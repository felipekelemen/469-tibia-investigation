# Rodada 41 — procedência de duas traduções alegadas e limites dos verificadores

**Resultado: inconclusivo. Nenhuma tradução validada ou nova candidata promovida.**
Os números associados às alegações históricas sobre Khundahamar e minotauros
pertencem ao corpus. Isso confirma quais sequências foram citadas, sem confirmar
os significados. A busca não recuperou um algoritmo completo nem um par
número/inglês autenticado por fonte autoral de Tibia.

Dois verificadores condicionais foram implementados e executados. Ambos
atingiram o limite de busca em exemplos sintéticos com solução conhecida,
falhando no critério de qualificação. Por isso, não foram aplicados às alegações
reais e não fornecem um resultado de compatibilidade ou incompatibilidade para
elas. A identificação numérica do corpus foi executada separadamente.

## O que foi encontrado nas fontes

A busca partiu da referência histórica recuperada na R40. O
[protocolo](../data/round41_protocol.json) limitou a aquisição antes de começar.
Foram **12 consultas textuais, sete operações de página e nove tentativas HTTP**,
sem repetir literalmente as 121 consultas inventariadas nas rodadas anteriores.
Isso não constitui uma revisão exaustiva da internet.

O [catálogo de fontes](../data/round41_sources.json) e o
[registro de aquisição](../data/round41_discovery_log.json) preservam URLs,
resultados e hashes das capturas locais. Cinco GETs comuns de páginas receberam
HTTP 403. Quatro consultas CDX retornaram listas vazias para os padrões
registrados; não demonstram que os originais nunca existiram ou nunca foram
arquivados. As datas históricas abaixo são **datas exibidas atualmente nos
posts**, não capturas contemporâneas autenticadas.

| Fonte | O que sustenta | Limite |
| --- | --- | --- |
| [TibiaBR, tópico 61176](https://forums.tibiabr.com/threads/61176-linguagem-dos-behloders-decifrada), data exibida 12/10/2005 | Trecho indexado atribui a alegação a Thy Mythical, com crédito Joe Decoder, e cita um endereço do fórum oficial terminado em `post7948610` | Endereço original truncado; página completa bloqueada; nenhum procedimento recuperado |
| [TibiaBR, republicação](https://forums.tibiabr.com/printthread.php?pp=40&t=439672), 08/12/2011 | Refere explicitamente o tópico de 2005 e muda a disposição das linhas numéricas | Republicação dependente, sem nova validação |
| [Torg, tópico 203396](https://torg.pl/tibia/203396-rozkodowany-469-jezyk-beholderow.html), 03/07/2007 | Reproduz texto encontrado em fórum inglês, assinado Thy Mythical, com alegação sobre minotauros | Sem algoritmo; a data correta exibida é 2007, apesar do identificador provisório `torg2006` de um GET |
| [Torg, coleção de Hellgate](https://torg.pl/tibia/265100-hellgates-library-469-spoilery-3.html), 14/03/2008 | Repete a associação com Khundahamar | Repetição da mesma alegação |

A [última página do tópico 203396](https://torg.pl/tibia/203396-rozkodowany-469-jezyk-beholderow-11.html)
contém uma reclamação pela ausência de técnica ou código. É opinião de um
participante; não prova fraude nem ausência de um método em outro lugar. Nem
todos os posts desse tópico foram examinados. As especulações sobre olhos e
aritmética nas republicações não são instruções de Knightmare ou da CipSoft.

## Alegações inglesas preservadas, sem adoção como tradução

O texto sobre Khundahamar é uma **alegação externa**:

> Forgotten through ages, lost into time, is the Khundahamar, the precious one.

A forma curta sobre minotauros também é uma **alegação externa**:

> Minotaurs are threat with inferior power and seemingly mages closest to truth.

A fonte da segunda também fornece uma paráfrase longa e diz que certas palavras
funcionais seriam dispensáveis. Preservamos a forma curta literalmente; não
retiramos palavras adicionais para facilitar um ajuste. Nenhuma das frases foi
gerada pelos nossos algoritmos. Plausibilidade na lore e antiguidade da postagem
não autenticam significado.

## Correspondência exata com os 70 livros

Removemos somente espaços e quebras de linha dos números, preservando zeros.
Os scripts rejeitam caracteres numéricos inesperados. A igualdade e todas as
ocorrências foram conferidas por busca de substring e por enumeração direta
de posições. Os resultados estão em
[round41_corpus_identity.json](../results/round41_corpus_identity.json).

| Alegação | Dígitos | Letras A–Z da frase fornecida | Correspondência |
| --- | ---: | ---: | --- |
| Khundahamar, versão em três linhas | 137 | 62 | Todo o livro ID `12`; trecho dos IDs `21` e `26` |
| Khundahamar, versão em quatro linhas | 137 | 62 | Exatamente a mesma sequência e frase |
| Minotauros, forma curta | 134 | 66 | Todo o livro ID `38` |

Os IDs são identificadores locais do corpus, de `0` a `69`, não numeração
física das estantes. O trecho de Khundahamar começa nas posições **7** e **33**
dos livros `21` e `26`, contando a partir de zero. Há três observações de fontes,
mas somente **dois pares numérico/inglês distintos**. As republicações e os
trechos reaproveitados não são validações semânticas independentes nem devem
ser separados entre descoberta e validação como se fossem novos exemplos.

## Modelo condicional e qualificação antes de usar dados reais

O [protocolo experimental](../data/round41_experiment_protocol.json) pergunta
se cada letra A–Z da frase fornecida pode receber uma única cadeia decimal
não vazia, concatenada na ordem original, produzindo os números. Não impõe
limite arbitrário de largura: cada imagem pode ter qualquer comprimento
positivo compatível com o comprimento total. Letras diferentes podem ter a
mesma imagem; códigos podem compartilhar prefixos. Não há apagamento,
preenchimento, anagramas ou palavras adicionais.

Esse é um verificador de uma família específica, não o algoritmo atribuído aos
autores históricos e não um tradutor que descobre inglês. Não cobre códigos de
palavras/conceitos, escolhas homofônicas por ocorrência ou regras contextuais.
Mesmo uma solução nesse modelo precisaria de avaliação independente para
ganhar qualquer valor como hipótese de tradução.

**Versão 1:** busca em profundidade com igualdade das imagens de letras
repetidas e restrições de comprimento e divisibilidade. **Versão 2:** acrescenta
uma condição necessária: uma imagem candidata de uma letra que ainda aparece
`r` vezes precisa caber em pelo menos `r` ocorrências não sobrepostas no restante
dos números. Isso é necessário porque uma concatenação válida ocupa intervalos
disjuntos. A contagem gulosa maximiza o número de intervalos idênticos de mesmo
comprimento; letras distintas continuam podendo compartilhar imagens.

Cada execução teve orçamento de **2.000.000 estados por caso**. `SAT` significa
que uma atribuição foi encontrada e recodificada; `UNSAT`, busca esgotada sem
atribuição; `UNKNOWN`, orçamento atingido. `UNKNOWN` nunca é uma rejeição do
texto. A versão 2 conservou o orçamento e foi congelada antes dos novos testes.

| Método e conjunto | Casos | Solução encontrada | Limite atingido | Falsa incompatibilidade |
| --- | ---: | ---: | ---: | ---: |
| V1, codificações positivas conhecidas | 30 | 25 | 5 | 0 |
| V2, novas codificações positivas | 30 | 29 | 1 | 0 |
| V2, repetição dos 30 positivos já vistos | 30 | 28 | 2 | 0 |

O critério previamente fixado exigia resolver todos os 30 positivos do conjunto
de qualificação. **Nenhuma versão passou.** O terceiro conjunto é desenvolvimento,
não validação nova. Há **90 avaliações de 60 codificações distintas**; cada lote
usa cinco frases sintéticas com chaves diferentes. Não são 90 textos ingleses
independentes. Nas duas baterias de 200 casos pequenos, o resultado concordou
com enumeração independente de todas as divisões possíveis dos números:
**400 comparações**, sem provar correção universal ou capacidade de tradução.

As primeiras execuções integradas abortaram ao atingir um positivo sem solução
encontrada no orçamento. Os scripts originais e seus hashes foram mantidos;
[v1](../data/round41_initial_execution.json) e
[v2](../data/round41_v2_initial_execution.json) registram as falhas. Coletores
separados completaram todos os casos congelados, sem mudar o solver ou esconder
os limites. Resultados:
[v1](../results/round41_dfs_qualification.json) e
[v2](../results/round41_capacity_qualification.json).

**Não foram executados ajustes às duas alegações reais nem os 396 controles
grandes planejados** (99 embaralhamentos e 99 sequências uniformes por par).
A etapa dependia de qualificação. Não existe taxa de aceitação desses controles
para relatar e não se pode concluir que as frases históricas são incompatíveis
com o modelo. A identificação dos números no corpus independe desses solvers.

## Decisão e próximo experimento justificável

O registro acrescenta H142 (autoria e algoritmo não autenticados), H143
(identidade numérica e dependência confirmadas) e H144 (verificadores sem
qualificação no orçamento). A busca limitada desta rodada está encerrada.
Não reabre o ciclo v3, que permanece **I — inconclusivo**.

Avar Tar, Knightmare e Chayenne continuam prioritários. Não houve novo ajuste
dessas falas, nova evidência para `3478`/BEHOLDER/BONELORD ou nova medição das
matrizes. As exclusões específicas da R40 continuam válidas, sem se estenderem
a toda cifra matricial.

Uma continuação computacional precisa primeiro resolver os casos positivos
limitados com um método distinto, demonstrar a segurança de suas restrições
e passar uma qualificação nova. Só depois caberia testar a compatibilidade
condicional dos pares e seus controles; ainda não seria uma tradução descoberta.
Na frente histórica, o alvo útil é o procedimento original ou uma fonte autoral
com texto e números, não mais republicações da mesma afirmação. Nenhuma falha
desta rodada demonstra que 469 não tem significado.

## Reprodução

```sh
make round41         # verifica fontes, hashes, fixtures e resultados registrados
make round41-full    # repete ambas as qualificações, incluindo casos limitados
python scripts/check_round41_publication.py
```

As duas primeiras rotinas não precisam da internet nem das capturas privadas.
`python scripts/run_round41.py --check-private` também confere hashes e trechos
das capturas locais quando presentes; isso não autentica autoria. Os scripts
integrados iniciais preservados não são o comando de reprodução recomendado:
eles abortam intencionalmente quando a qualificação falha.

O protocolo de reprodução pública verifica também o encerramento v3, a
publicação R40 e a suíte automatizada. A reprodução usa uma cópia somente dos
arquivos públicos no mesmo ambiente, sem afirmar revisão externa ou um sistema
operacional independente. O registro final está em
[round41_clean_replay.json](../results/round41_clean_replay.json).

A execução final passou nos quatro comandos previstos: encerramento v3,
publicação R40, repetição completa das qualificações R41 e **358 testes**.
Os 1.115 arquivos do snapshot permaneceram intactos. Todos os resultados dos
solvers, inclusive os limites, coincidiram com os registros originais. O manifesto
de publicação posterior vincula este relatório final e os logs; passar na
reprodução confirma o registro da falha de qualificação, não a aprovação dos
verificadores para traduzir 469.

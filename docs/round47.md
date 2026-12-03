# Rodada 47 — códigos de um ou dois dígitos controlados por prefixos

**Nenhuma tradução confiável foi encontrada nas falas prioritárias.** Esta
rodada ataca uma família diferente das conversões de inteiros em base26:
uma tabela de letras diretamente sobre os dígitos. A avaliação recupera 8/10
textos longos conhecidos, mas continua fraca nos curtos. Os resultados abaixo
são buscas heurísticas, não uma exclusão de toda a família.

## Regra testada

Escolhemos dois dígitos de prefixo. Os outros oito dígitos representam letras
diretamente. Um prefixo consome também o dígito seguinte e forma uma célula de
dois dígitos. O segundo dígito pode ser outro prefixo; ele não inicia uma nova
célula. Assim, a tabela possui 8 + 20 = 28 células: 26 letras diferentes e duas
posições não usadas. Nenhuma célula é apagada ou produz espaço nesta rodada.

Enumeramos todos os 45 pares de prefixos. Um prefixo pendente no fim da entrada
ou mais de 26 células distintas observadas invalida aquela configuração.
Qualquer atribuição injetiva das células observadas a letras pode ser completada
para a tabela inteira; as posições não observadas não constituem previsões.

Em Avar e Knightmare, concatenamos os **dígitos brutos** dos grupos antes de
separar as células. Células e palavras podem atravessar os espaços apresentados
no jogo. Mantemos o zero isolado de Knightmare. As duas partes de Chayenne
começam em fronteiras de célula e permanecem separadas, com a mesma tabela.
Não atravessamos essa separação com palavras ou quadramas.

A direção é normal e cada mensagem começa no início de uma célula. Não há
camada aritmética, homofonia, código de palavra inteira, inversão ou remoção
de dígitos. Esses limites fazem parte da hipótese, não são fatos sobre 469.

A revisão local distingue a proposta das R20/21 (ordinais/ASCII e operações
decimais), R23 (dígito para unidade de letras) e R42 (compatibilidade com frases
fornecidas). A busca nos registros e fontes arquivadas não localizou execução
anterior deste ataque específico; isso não estabelece novidade mundial.

## Busca e controle de seleção

O [protocolo](../data/round47_protocol.json), os controles e o
[manifesto original](../data/round47_reference/initial_execution_manifest.json)
foram fixados antes do primeiro ajuste. O
[manifesto atual](../data/round47_execution_manifest.json) registra a correção
de gravação descrita abaixo. Nenhuma frase inglesa desejada entra no ataque.

Reutilizamos o modelo de quadramas, léxico e pontuação de palavras da R45,
com hashes conferidos. Para cada par válido, duas buscas com sementes fixas
usam 32 reinícios de 20.000 passos, até oito candidatas para refinamento e
até 12 passes de trocas. Guardamos a melhor saída de cada busca, não todos
os textos visitados. A seleção final maximiza a pontuação conjunta por letra
entre todos os prefixos e buscas, com desempate determinístico.

Prefixos diferentes produzem extensões diferentes. A pontuação por letra não
é uma probabilidade do texto numérico original. A avaliação com prefixo
desconhecido e os controles repetem essa seleção completa; não fornecemos ao
ataque real a separação correta usada para fabricar os controles positivos.

## Recuperação de textos conhecidos

São 30 janelas naturais de *Silas Marner* e *North and South*, dez por perfil,
sem sobreposição entre si nem com as posições usadas na R46. Não há ocorrência
integral dessas janelas nas fontes que treinam o pontuador; todas as palavras
estão no léxico. As obras já foram usadas em outras frentes do projeto.

Uma tabela aleatória é sorteada antes de selecionar a janela por elegibilidade
de comprimento. Os grupos têm exatamente as extensões decimais dos alvos. O
sexto grupo do perfil Knightmare é literalmente `0`. Chayenne tem partes de
36 e 13 dígitos, separadas em fronteira de palavra e célula. Não impomos todas
as repetições, frequências de dígitos ou ausência de zeros iniciais dos alvos.

| Perfil | Letras inteiramente corretas | Palavras e espaços inteiramente corretos | Par de prefixos correto | Acerto médio de letras com prefixos fornecidos |
| --- | ---: | ---: | ---: | ---: |
| Avar | 8/10 | 6/10 | 10/10 | 99,00% |
| Chayenne | 1/10 | 1/10 | 10/10 | 33,90% |
| Knightmare | 0/10 | 0/10 | 5/10 | 11,81% |

Fornecer os prefixos corretos, em uma análise diagnóstica das mesmas buscas,
não aumenta o número de mensagens integralmente recuperadas. Não são novas
amostras. Uma chave errada supera a pontuação verdadeira em 2/10, 4/10 e
10/10 seleções completas, respectivamente; com prefixos fornecidos, são
2/10, 4/10 e 9/10. Mesmo uma palavra quase correta pode ser falsa:
`COME THE LIFE HIDDEN WITH GOD` vira `COME THE LIVE HIDDEN WITH GOD`.

**Limite de representatividade:** as tabelas aleatórias usam muitas células
de dois dígitos. Os positivos contêm 64–74, 26–31 e 12–16 letras; os parsers
válidos nas entradas reais produzem 88–104, 36–46 e 17–23. Igualar o número
de dígitos não igualou o número de letras nem sua distribuição. Não tratamos
essa avaliação como certificação de tradução dos alvos reais.

## Saídas reais, sem correção ou complementação

Avar seleciona prefixos `0,7`, mas mistura fragmentos como `INTO NAT REN DOOM`
e `ON GROWN STOP IN GOT ON`, com duas letras fora da segmentação lexical.
Não há mensagem inglesa coerente. As duas buscas concordam nessa saída,
mostrando novamente que convergência não autentica uma leitura. O resultado
integral e a chave estão em
[round47_targets.json](../results/round47_targets.json).

Chayenne seleciona `1,5` e produz:

```text
WIT I THING WITH AND AILS TOO NO ME
[S] SURE LAY I
```

Knightmare seleciona `6,7` e produz:

```text
AN THE MORE IS AND MANY
```

São **saídas do otimizador, não traduções**. `[S]` indica uma letra sem palavra
lexical selecionada. Não corrigimos WIT para WITH nem completamos frases.
Transferir as chaves sem reajuste não confirma inglês; células não observadas
são marcadas com `?`. A chave selecionada em Chayenne deixa um prefixo pendente
em Knightmare. Textos já expostos e cópias dos livros não viram validação cega.

## Controles aleatórios

Foram gerados 114 controles novos, 19 por fonte e família. Preservamos as
extensões dos grupos, a identidade de grupos repetidos e o zero isolado; grupos
com vários dígitos começam sem zero. O embaralhamento preserva adicionalmente
as contagens de dígitos de cada grupo. Todos recebem a mesma busca de prefixos,
alfabeto e segmentação, seguida pela mesma seleção da maior pontuação.

| Fonte | Embaralhados com pontuação ≥ real | Uniformes com pontuação ≥ real |
| --- | ---: | ---: |
| Avar | 11/19 | 3/19 |
| Chayenne | 8/19 | 7/19 |
| Knightmare | 10/19 | 9/19 |

As caudas com correção `+1` são, respectivamente, 0,60/0,20; 0,45/0,40;
0,55/0,50. A resolução é 1/20. Nenhuma fornece uma separação convincente entre
a fala real e controles que também admitem fragmentos ingleses. Esses números
não são probabilidades de tradução correta nem corrigem todas as tentativas
históricas. Não é uma prova de origem aleatória das mensagens.


## Resultado exato sobre 3478

Com 3478 como entrada completa, 15 pares de prefixos produzem quatro letras,
21 produzem três, um produz duas e oito deixam prefixo pendente. Portanto,
**3478 não pode representar diretamente BEHOLDER nem BONELORD nesta família**:
ambos têm oito letras. Cada célula consome pelo menos um dígito e emite uma letra.

É uma incompatibilidade do mecanismo definido, não uma conclusão sobre 3478
como identificador, código de palavra inteira ou componente de outra cifra.
O [diagnóstico reproduzível](../results/round47_structure.json) enumera os 45 casos.
Não acrescentamos uma associação não demonstrada com as matrizes de Hellgate.

## Verificação e próximo passo

O primeiro processamento completou as buscas, mas falhou ao serializar o total
de controles que superavam a pontuação real: `numpy.int64` não é aceito pelo
JSON padrão. A correção converte apenas esse contador em `int`. O código e
manifesto iniciais, o registro da falha e a
[correção explícita](../data/round47_correction.json) foram preservados.
As buscas dos controles não salvos foram repetidas com os mesmos dados e
sementes. Os arquivos de avaliação e alvos mantiveram os mesmos hashes.
Isso não é uma nova amostra nem alteração do ataque após observar as saídas.

A execução completa contém **10.526 chamadas do solucionador**: 2.170 na
avaliação, 220 nos alvos e 8.136 nos controles. A recuperação técnica repetiu
as 8.136 chamadas dos controles; essas repetições não aumentam a amostra.

`make round47` verifica os dados, hashes do modelo, todas as chaves e saídas
retidas, contagens e controles. `make round47-full` repete todas as buscas e
compara os resultados completos. A verificação de publicação confere também
a enumeração de 3478 e que a única mudança no ataque foi a conversão do contador.

A reprodução completa em cópia somente com arquivos públicos confirmou
resultados idênticos e passou nos **398 testes**. O trabalho completo da rodada
levou 485,6 segundos nessa repetição; a suíte levou 22,9 segundos. Não houve
uso de rede nem alteração dos arquivos copiados. É uma repetição no mesmo
ambiente, não uma revisão por pesquisadores externos.

A próxima extensão priorizada é atribuir uma célula explicitamente a **espaço
entre palavras**, com 26 letras e uma posição não usada. Isso impõe fronteiras
verificáveis e pode reduzir a ambiguidade que o pontuador livre não resolve.
O zero não será removido arbitrariamente: se representar espaço, essa regra
deverá valer em todas as ocorrências sob a mesma chave. Antes dos alvos, serão
fixadas as regras de espaços iniciais/finais, repetidos e fronteiras dos
fragmentos, com nova avaliação de recuperação e controles equivalentes.
A avaliação também deverá incluir tabelas com letras frequentes nas células
curtas, para reduzir a diferença de densidade observada nos positivos da R47.
Essa extensão ainda não foi executada.

# Rodada 44 — descobrir palavras com um alfabeto completamente desconhecido

**Não encontramos uma tradução confiável.** Executamos um ataque novo para
descobrir o inglês e a chave conjuntamente, sem fornecer uma frase desejada
nem exigir uma glosa oficial. Avar Tar é incompatível com a família definida;
Knightmare admite muitas leituras lexicais, sem identificação de uma mensagem.
O [plano v4](mission_plan_v4.md) adota traduções locais de alta confiança como
objetivo suficiente. O plano v3 permanece como registro histórico.

## Hipótese e diferença em relação ao trabalho anterior

Cada grupo decimal é um inteiro que representa uma palavra em base 26. Seus
algarismos nessa base recebem letras por uma permutação desconhecida, constante
em toda a mensagem. São examinadas representação canônica e bijetiva, em ordem
normal e invertida. O zero isolado é um símbolo na canônica; é inválido na
bijetiva. Não se inventa uma exceção para apagá-lo.

A R28 examinou 312 alfabetos afins. Aqui, o espaço de chaves inclui todas as
**26! permutações**, pesquisadas implicitamente por restrições exatas entre
palavras. Não enumeramos 26! chaves uma a uma. A fronteira de uma palavra por
grupo é uma suposição mais restrita que a possibilidade de palavras internas
permitida na R28; portanto, esta rodada não engloba toda aquela família.

O léxico conserva as 122.368 formas normalizadas da CMU, incluindo nomes,
abreviações e a adição hipotética BONELORD já declarada. Nenhuma palavra da lore
foi acrescentada depois de ver as saídas. Os primeiros dez grupos de Avar
também foram ajustados separadamente, com transferência previamente definida
para os demais grupos e outras fontes, se existisse chave compatível.

[Protocolo](../data/round44_protocol.json),
[40 textos e 160 codificações](../data/round44_fixtures.json) e
[hashes de execução](../data/round44_execution_manifest.json) foram fixados
antes das buscas reais. Limites por ajuste: 100.000 nós ou 1.000 leituras.
Um limite nunca é chamado de incompatibilidade. Contam-se leituras observadas,
não as permutações indistinguíveis das letras que não aparecem.

## Capacidade real do ataque

Selecionamos 20 janelas longas e 20 curtas, sem sobreposição de posições, em
*The Scarlet Letter* e *Little Women*. As fontes do pontuador são outras quatro
obras. O texto integral de cada janela não aparece nas fontes do pontuador.
As janelas são prosa contínua, não necessariamente frases completas.

Cada janela foi codificada nas quatro configurações. Isso produz 160 ajustes,
mas são **40 textos**, não 160 observações independentes. As quatro versões
preservam as mesmas restrições de letras e tiveram resultados iguais por
perfil. O alfabeto verdadeiro não é entrada do solucionador.

| Perfil, por configuração | Texto verdadeiro encontrado | Único e correto | Primeiro entre os encontrados | Busca completa |
| --- | ---: | ---: | ---: | ---: |
| 20 palavras, 70–105 letras | 20/20 | 2/20 | 17/20 | 20/20 |
| 7 palavras, 17–25 letras | 1/20 | 0/20 | 0/20 | 0/20 |

Todos os ajustes curtos atingiram 1.000 leituras. Encontrar a verdade em apenas
um deles **não exclui** sua presença nas partes não percorridas. O modelo de
unigramas/bigramas ranqueia apenas as saídas encontradas; não calcula um máximo
global nem uma probabilidade de a tradução estar correta. Os controles longos
são suficientes para demonstrar recuperação em parte desse domínio; os curtos
mostram que este método não qualifica a escolha semântica de Knightmare.

## Resultados das falas e controles

| Entrada | Canônica normal | Canônica invertida | Bijetiva normal | Bijetiva invertida |
| --- | --- | --- | --- | --- |
| Avar Tar, 20 grupos | Incompatível | Incompatível | Incompatível | Incompatível |
| Avar Tar, primeiros 10 | Incompatível | Incompatível | Incompatível | Incompatível |
| Knightmare | ≥1.000 leituras | ≥1.000 leituras | Zero inválido | Zero inválido |

Todas as incompatibilidades de Avar terminaram sem atingir limites. Como não
houve chave no prefixo, não há transferência para suas outras dez palavras,
Knightmare ou Chayenne. Os longos fragmentos de Chayenne **não foram rejeitados
por tamanho**: não assumimos que cada fragmento inteiro seja uma palavra.
Não há nova leitura dos livros nesta rodada.

Exemplos literais do topo encontrado para Knightmare, **não traduções**:

```text
HAS TO HUNG HELD HAD I MY
WAS TO BUDS HERS HAS I MY
```

Esses exemplos ilustram a limitação de reunir palavras compatíveis: não
formam uma mensagem inglesa convincente nem oferecem confirmação na lore.
As chaves e outras saídas estão nos
[resultados reais](../results/round44_targets.json). Não se afirma que são as
melhores saídas entre todas as soluções possíveis.

Repetimos a busca inteira, com as quatro variantes, em 396 mensagens de
controle: 99 embaralhamentos internos e 99 sequências uniformes por fonte.
Conservamos comprimentos, repetições de grupos e o zero isolado; os
embaralhamentos também conservam os dígitos de cada grupo. Grupos distintos
podem colidir por acaso: só as repetições originais são impostas.

| Controle | Mensagens com alguma leitura lexical | Mensagens sem decisão |
| --- | ---: | ---: |
| Avar, dígitos embaralhados | 0/99 | 0/99 |
| Avar, dígitos uniformes | 0/99 | 1/99 |
| Knightmare, dígitos embaralhados | 99/99 | 0/99 |
| Knightmare, dígitos uniformes | 99/99 | 0/99 |

São 1.584 ajustes de controles. Duas orientações de um controle de Avar
atingiram o limite de nós. Nos controles de Knightmare, 391 ajustes atingiram
1.000 leituras, cinco foram incompatíveis e 396 tiveram zero inválido.
Todos os 198 controles de Knightmare têm pelo menos uma leitura em alguma
configuração. Logo, compatibilidade lexical não distingue a fala real desses
controles. Esta medida não é um teste de significado nem um p-valor semântico.

## Conferência e limites

O solucionador concordou com um oráculo de todas as injeções em 400 casos
pequenos. Uma segunda implementação, com dicionários e listas em lugar de
conjuntos de bits, concordou com outro lote de 200 casos e confirmou os quatro
negativos completos de Avar. Ela examinou 7.264.342, 90.694, 3.175.722 e 81.896
candidatos, respectivamente; isso não é o número de chaves completas.
A conversão numérica também foi comparada com a implementação anterior.

Uma tentativa diagnóstica posterior de obter um subconjunto mínimo de palavras
falhou: seu verificador de ordem fixa chegou a 5.000.001 tentativas. O registro
[dessa limitação](../data/round44_diagnostic_attempt.json) e seu código foram
preservados. Não alegamos certificado mínimo. A verificação alternativa usa
as mensagens inteiras e seleção da variável mais restrita. A falha não alterou
os resultados congelados do ataque principal.

O negativo vale para **uma palavra por grupo, estes dois codecs, estas duas
direções, uma permutação global e este léxico**. Não exclui múltiplas palavras
por grupo, vocabulário ausente, outra língua, homofonia, estado ou transposição.
Os textos reais já estavam expostos; a transferência prevista não seria uma
validação semântica cega. Tampouco há evidência nova de origem sem texto.

Reprodução: `make round44` audita artefatos, entradas, testemunhos e a segunda
implementação; `make round44-full` repete todas as buscas e os controles.
O próximo ataque priorizado é segmentação interna desconhecida, mantendo
alfabeto compartilhado e contabilizando as leituras concorrentes.

A reprodução em uma cópia apenas dos arquivos públicos repetiu os resultados
e passou nos **380 testes**. Foram 131,8 segundos para a reprodução completa
desta rodada e 18,6 segundos para a suíte, nesta máquina. É uma execução limpa
no mesmo ambiente, não uma revisão por pesquisadores externos.

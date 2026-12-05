# Plano v5, etapa 2 — informação disponível e dependências

Executada em 4 de dezembro e consolidada em 5 de dezembro de 2026 sobre `d49426838fa08527fab88c5f15785a66c7ee85e8`.
**A lacuna das planilhas foi fechada. A tokenização continua não autenticada;
nenhuma tradução ou origem sem texto foi demonstrada.** Esta é uma auditoria
do plano v5, não outra família de cifras nem uma R50 automática.

## 1. Originais XLSX recuperados e comparados

Baixamos os quatro objetos LFS referidos pelo commit upstream já registrado
`4d726a8de7af1f2216bd48d9b86165e0c50616b6`. HTTP 200, tamanho e SHA-256 coincidem
com cada ponteiro. A primeira conexão no sandbox falhou no proxy; o acesso
normal fora desse sandbox funcionou. Não alteramos os clones/fontes congelados.

| Workbook | Bytes | Livros comparados | Divergências nas cinco colunas verificadas | Tabela de códigos |
| --- | ---: | ---: | ---: | --- |
| bonelord_469_iter129.xlsx | 18.110.642 | 70 | 0 | 99/99 rótulos e contagens iguais |
| bonelord_469_iter129_frontier.xlsx | 15.698.350 | 70 | 0 | 99/99 rótulos e contagens iguais |
| bonelord_469_iter129_stab.xlsx | 15.698.340 | 70 | 0 | 99/99 rótulos e contagens iguais |
| archive/bonelord_469_iter141.xlsx | 579.102 | 70 | 0 | Aba DigitCodeMap_Auto ausente |

Colunas: `Digits`, `DecodedBase`, `DigitsLen`, `BaseLen`, `InsertedZeros`,
associadas por `BookID`. Todos os IDs aparecem exatamente uma vez. São os
mesmos 11.263 dígitos, 5.729 símbolos e 195 omissões. As 70 células de dígitos
em cada arquivo são strings XML; nenhum inteiro longo foi convertido em float.
As células selecionadas não têm fórmulas. Não recalculamos fórmulas do workbook
nem auditamos suas colunas de tradução como se fossem verdade de referência.

O nome iter129 não implica que todas as abas tenham essa mesma versão: os
arquivos contêm muitas iterações. Os nomes de arquivo não são datas de autoria.
A extração preliminar exigiu corrigir o tratamento de uma célula inlineStr
vazia; isso ocorreu antes do congelamento da implementação, com teste específico.

Um segundo leitor, por árvore XML completa em vez de iterparse por linhas,
conferiu **3.148 células selecionadas** contra os bytes originais. A concordância
é mecânica entre artefatos da mesma linhagem comunitária. Não é evidência de que
CipSoft usou a tabela, nem prova de fronteiras únicas ou de letras inglesas.

Os 50 MB de workbooks ficam em cache local ignorado; URLs, ponteiros, hashes,
células pertinentes e scripts são públicos. Isso permite baixar e verificar
os mesmos objetos sem inflar novamente o repositório. [Fontes](../data/information_v5/workbook_sources.json),
[extrações](../data/information_v5/workbook_extracts.json),
[registro HTTP/hash](../results/information_v5_workbook_fetch.json).

## 2. Quais conclusões dependem da representação

O [mapa de dependências](../data/information_v5/dependency_map.json) cobre as
principais conclusões das R1–49 em 14 grupos revisados manualmente. Não é
análise estática exaustiva de cada programa. Rodadas mistas têm mais de uma linha.

- Códigos/símbolos importados condicionam a reconstrução, vários ataques
  homofônicos nos livros, regras de zeros e o canal residual por rótulo.
- Igualdade de dígitos, contenção, histogramas e reutilização literal independem
  desses códigos. Ler `normalized_books.json` não implica usar seus símbolos:
  é necessário conferir qual campo o cálculo utiliza.
- Kharos/ID22 exemplifica a distinção: igualdade de histogramas é raw; rejeitar
  conservação do inventário importado é uma conclusão condicional diferente.
- R17 falhou em controles de descoberta de segmentação; R18 contou ambiguidades
  em famílias fornecidas. Nem XLSX consistente nem compressão resolvem esse ponto.
- R44–49 usam números/dígitos das falas e modelos próprios. Seus negativos não
  dependem de aceitar o mapa 99→14 ou de remover os 195 zeros dos livros.
- R29 falhou na qualificação de origem e não atribuiu ao jogo um rótulo T/N/M.

Não há motivo para descartar todos os negativos por causa da tokenização; tampouco
para promover a camada importada a uma descoberta agora que os XLSX concordaram.

## 3. Reutilização medida diretamente nos dígitos

Entrada numérica: cópia original s2ward empacotada na R30, conferida contra o
campo bruto normalizado. Janelas sobrepostas são contadas dentro de cada livro,
sem concatenação entre livros. Não há ajuste de inglês, chave ou tokenização.

| Comprimento k | Janelas observadas | Strings distintas | Strings em mais de um livro | Posições cobertas por igualdade com outro livro | Contextos internos diferentes dos dois lados |
| --- | ---: | ---: | ---: | ---: | ---: |
| 8 | 10.773 | 1.956 | 1.149 | 11.034/11.263 = 98,0% | 40 |
| 12 | 10.493 | 2.497 | 1.347 | 10.801/11.263 = 95,9% | 23 |
| 16 | 10.213 | 2.818 | 1.427 | 10.573/11.263 = 93,9% | 5 |
| 24 | 9.653 | 3.246 | 1.494 | 10.258/11.263 = 91,1% | 4 |

“Contextos diferentes dos dois lados” significa pelo menos dois dígitos anteriores
e dois posteriores para a mesma string; não conta bordas de livro como dígitos.
Os exemplos e todas suas ocorrências/posições estão no resultado. Há também
contagem separada que inclui bordas. Essas strings se sobrepõem: **23 não são
23 amostras independentes**, nem palavras descobertas. Ramificações podem ser
cópia com recombinação, coincidências ou propriedades de outra codificação.

Reproduzimos componentes 70; 70; 68+2; 67+2+1, respectivamente. Conectividade
é transitiva: não significa que todos os pares compartilhem o mesmo trecho.
Reproduzimos as 31 relações dirigidas de contenção envolvendo 20 livros contidos.
Não inferimos tamanho amostral efetivo ou bits de conteúdo dessas contagens.

### O que realmente são os 58 dígitos

Na divisão histórica 0–55 versus 56–69, o reservado contém 2.499 dígitos:

| k | Dígitos cobertos | Todos os não cobertos | Trechos restantes com tamanho≥k | Dígitos nesses trechos |
| --- | ---: | ---: | ---: | ---: |
| 8 | 2.460 | 39 | 1 | 28 |
| 12 | 2.414 | 85 | 3 | 58 |
| 16 | 2.390 | 109 | 3 | 70 |
| 24 | 2.340 | 159 | 4 | 126 |

Em k12, outros 27 dígitos não cobertos ficaram em trechos menores que 12 e foram
excluídos daquele reservado. Nem 85 nem 58 medem toda a informação do corpus.
A divisão 50/20 da R29 também foi reproduzida: cobertura 3.394/3.489 em k12 e
3.304/3.489 em k24. Repetir a medição não torna esses dados cegos.

### Concordância das falas prioritárias

Reproduzimos as partes de Chayenne em 11 e 9 livros. `3478` ocorre 24 vezes em 24 livros;
`4378` não ocorre nos 70 livros, e permanece literal em Avar. `345` ocorre 40 vezes
em 37 livros; `453`, uma vez. São buscas exatas de grupos, incluindo ocorrências
dentro de strings maiores; não identificam fronteiras ou significados. Os
pequenos números não recebem probabilidade de acaso nem tradução por essa contagem.

## 4. Estatística: medições, lacunas e limites

[Inventário de lacunas](../data/information_v5/statistical_gaps.json) e
[desenho de capacidade](../data/information_v5/diagnostic_design.json).
Não implementamos nem aplicamos um novo classificador de origem nesta etapa.
O desenho é prospectivo; não é outro experimento já qualificado.

No corpus, entropias empíricas H0/H1/H2 são 3,2647/2,9184/1,9044 bits. Medimos
igualdade e correlação numérica nas distâncias 1/2/5/10/20/50, além de distância
média em dois layouts explícitos. Nenhum p-valor ou probabilidade de origem foi
atribuído. Entropia condicional empírica não é taxa de entropia; amostras curtas,
contextos raros e cópias afetam fortemente a estimativa.

Nas falas, os grupos exibidos foram tratados como fragmentos separados para
essas medidas, sem transições inventadas entre grupos. Isso é uma convenção
descritiva, diferente dos ataques que concatenavam alguns grupos. Comparar as
estimativas pequenas com 11 mil dígitos sem igualar comprimento/estrutura seria
enganoso. Chayenne, sendo cópia, não valida processo autoral independentemente.

Distâncias brutas entre teclado linear e numérico têm geometrias diferentes;
a menor média não demonstra preferência por teclado. Sem dados independentes
de digitação humana e positivos cifrados/copiados, não identificam autoria.
Os testes de geração e compressão existentes, sobretudo R29, continuam relevantes.

Uma futura comparação precisa ter pergunta operacional delimitada, controles
novos, casos com cópia e cifras fora da família. O desenho inclui o limite de
identificabilidade de texto com máscara aleatória: falhar nesse caso proíbe um
veredicto universal de ausência de texto. Não vamos construir um classificador
se ele não puder discriminar uma hipótese acionável.

## Verificação, decisão e próxima etapa

Protocolo e 13 insumos foram congelados antes das novas medições raw. Os headers
e a concordância preliminar das planilhas já tinham sido inspecionados, conforme
declarado; não reivindicamos descoberta cega. Outra implementação verificou 280
coberturas por livro e 136 máscaras de reservado com buscas diretas por pares,
além da leitura XML. A reprodução pública mínima passou sem cache de workbooks ou rede. **422 testes
automatizados passaram** no checkout; os seis testes desta auditoria também
passaram nessa cópia mínima. São verificações internas na mesma infraestrutura.

```sh
make information-audit
# Reprodução opcional a partir dos XLSX originais, exige rede/cache:
python3 scripts/information_v5_workbooks.py --fetch
python3 scripts/check_information_v5.py --workbooks
make test
```

**Etapa 2 entregue:** mapa de dependências, auditoria de cópia, lacuna XLSX fechada,
medidas descritivas e desenho para capacidade futura. Não há candidata de tradução.
Os 23 contextos ramificados são entradas para comparar estrutura/proveniência;
não bastam sozinhos para reabrir outra variante de cifra.

**Próximo passo: etapa 3**, pesquisa dirigida das lacunas de autoria/contexto e
concordância com localizações atestadas. Antes de qualquer novo ataque, manter
as condições do plano v5. Sem restrição nova ou capacidade discriminante, encerrar
o ciclo inconclusivo; não converter a auditoria em sequência ilimitada de testes.

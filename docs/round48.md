# Rodada 48 — um espaço codificado e fronteiras verificáveis

**Nenhuma tradução confiável foi encontrada.** Avar Tar é incompatível com a
família estrita e o dicionário testados, com verificação separada. Chayenne e
Knightmare continuam admitindo muitas leituras lexicais sem uma mensagem
coerente identificada. A conclusão não é que os textos originais não tenham
tradução.

## Hipótese executada

Mantemos os códigos de um ou dois dígitos da R47, mas agora a tabela contém
26 letras diferentes, **uma célula que emite espaço** e uma posição não usada.
Enumeramos os 45 pares de dígitos de prefixo e as 28 células possíveis para
espaço: **1.260 escolhas estruturais por mensagem**.

Um prefixo consome o dígito seguinte literalmente. A direção é normal, cada
entrada começa numa fronteira de célula e nenhum zero é apagado. Avar e
Knightmare concatenam seus grupos numéricos antes da separação das células.
As duas partes de Chayenne permanecem separadas, com a mesma tabela e sem
palavras atravessando a separação. Espaços codificados no começo, no fim ou
repetidos são proibidos. Um espaço pode não ocorrer na mensagem; nesse caso,
suas possíveis posições não observadas são agrupadas e não viram previsões.

Todas as palavras precisam pertencer ao léxico fixado de 122.368 formas CMU,
incluindo nomes, siglas e a adição histórica BONELORD. Reutilizamos o
solucionador de restrições da R44, com correspondência injetiva entre células
e letras, até 100.000 nós e 1.000 soluções por ajuste. Um limite atingido
permanece **incompleto**, mesmo que encontre muitas palavras.

O pontuador de bigramas de palavras e a ordem de busca por frequência também
vêm da R44. O contexto recomeça em cada parte de Chayenne. Guardamos as cinco
melhores candidatas por ajuste e o hash de todos os textos encontrados.
Selecionamos o melhor texto **encontrado**, não um máximo global quando há
limites. Nenhuma frase desejada ou glosa da lore foi fornecida ao programa.

[Protocolo](../data/round48_protocol.json),
[dados positivos](../data/round48_fixtures.json),
[controles](../data/round48_null_inputs.json) e
[manifesto](../data/round48_execution_manifest.json) foram fixados antes dos
ajustes. Não houve correção do ataque após observar os resultados desta rodada.

## Avaliação de recuperação

Selecionamos 60 janelas naturais de *Silas Marner* e *North and South*, sem
sobreposição de posições entre si ou com as usadas nas R46/47. As obras já
apareceram em outras frentes do projeto. Não há ocorrência integral das
janelas nas fontes do pontuador; todas as palavras estão no léxico.

Cada perfil tem dez textos com tabela aleatória e dez com os oito caracteres
mais frequentes do treinamento nas células curtas: espaço, E, T, A, O, I, N e
H. A tabela é sorteada antes da escolha da janela por comprimento, sem usar
o resultado da busca. Conservamos as extensões numéricas dos grupos, o sexto
grupo `0` de Knightmare e as partes de 36/13 dígitos de Chayenne.

| Perfil / tabela | Texto verdadeiro encontrado | Texto completo escolhido, com espaços | Recuperação única e busca completa | Casos com algum limite |
| --- | ---: | ---: | ---: | ---: |
| Avar / aleatória | 9/10 | 8/10 | 1/10 | 2/10 |
| Avar / frequentes nos códigos curtos | 10/10 | 10/10 | 1/10 | 0/10 |
| Chayenne / aleatória | 4/10 | 3/10 | 0/10 | 8/10 |
| Chayenne / frequentes nos códigos curtos | 9/10 | 6/10 | 0/10 | 4/10 |
| Knightmare / aleatória | 3/10 | 1/10 | 0/10 | 10/10 |
| Knightmare / frequentes nos códigos curtos | 5/10 | 0/10 | 0/10 | 10/10 |

Os prefixos e a célula de espaço não são fornecidos ao ataque. No perfil
Knightmare com tabela de frequências, fornecer a estrutura correta como
diagnóstico selecionaria duas leituras verdadeiras; a seleção entre todas as
estruturas escolheu outras. A ambiguidade não se resume à busca do alfabeto.

As janelas são diferentes entre os desenhos; não é uma comparação pareada
com a R47 nem uma demonstração causal de ganho pela frequência. Também não
igualamos todas as repetições ou frequências do jogo. Nas tabelas aleatórias,
os perfis contêm 63–78, 26–33 e 13–16 caracteres, contando espaços. Nas tabelas
de frequências, contêm 81–89, 34–39 e 16–21. Os números de letras são menores.
Grupos sintéticos podem começar em zero por serem cortes de um fluxo bruto.

## Avar: negativo exato dentro da família definida

Das 1.260 escolhas estruturais, 446 violam as regras de prefixo/espaço. As
814 restantes não admitem uma atribuição de letras que forme apenas palavras
do léxico. Agrupar células de espaço não observadas reduz essas últimas a
484 ajustes lexicais, todos completos e sem limite atingido.

Uma segunda implementação percorre os dígitos por estados e confere as regras
de espaço. Para cada ajuste lexical de Avar, encontrou ao menos uma palavra
cujo padrão de repetição de letras é incompatível com **todas** as palavras do
mesmo comprimento no léxico. Não depende da pontuação de inglês.

O [certificado](../results/round48_certificates.json) identifica os casos.
Isso exclui precisamente a tabela, enquadramento, espaços estritos, injeção
de letras e léxico declarados. Não exclui outras línguas ou vocabulários,
homofonia, início no meio de uma célula, palavras/conceitos inteiros ou outras
camadas de cifra. Não é prova de ausência de texto em Avar.

## Chayenne: restrição estrutural, sem tradução identificada

Restam cinco configurações: prefixos `0,1`, `1,2`, `1,3`, `1,8` ou `1,9`,
sempre com a célula `5` como espaço. Todas têm testemunhas lexicais; uma
atinge o limite de soluções. Foram encontrados **1.323 textos distintos**,
um limite inferior para a família completa.

A primeira saída, com prefixos `1,3`, é:

```text
HE I WEB SHE WYBLE US NOBORU
SSN OU UY BE
```

Outra saída próxima é `HE A FEB SHE FIBRE YS NOBODY / SSN OY YI BE`.
São combinações permitidas pelo léxico, não frases inglesas coerentes. Não
atribuímos significado a nomes, siglas ou fragmentos para completar uma
tradução. A restrição a `5` é **condicional à família e ao léxico**, não uma
descoberta autenticada de que esse dígito significa espaço em Tibia.

## Knightmare: muitas alternativas e limites de busca

Restam 30 configurações com testemunhas lexicais; dez atingem o limite de
soluções. Encontramos **11.339 textos distintos**, sem esgotar as possibilidades.
As primeiras saídas incluem:

```text
SHE DAELIM TO ASK
SHE GAELIC TO ASK
THIS KIND NOVELTY
```

Nenhuma estabelece uma mensagem verificável. Não corrigimos palavras nem
inserimos termos como OF para melhorar a gramática. O desempenho fraco nos
positivos curtos e as alternativas impedem tratar a primeira pontuação como
decifração. Chaves selecionadas transferidas sem reajuste também não confirmam
texto; células não observadas ficam `?`.

## Controles e seleção

Executamos 114 controles novos, preservando comprimentos, grupos repetidos e
o zero isolado. Os embaralhados preservam adicionalmente as contagens de
dígitos de cada grupo. Cada controle recebe a busca estrutural e lexical
inteira, os mesmos limites e a mesma seleção.

| Fonte | Embaralhados com alguma leitura lexical | Uniformes com alguma leitura lexical | Pontuação ≥ real: embaralhados / uniformes |
| --- | ---: | ---: | ---: |
| Avar | 0/19 | 0/19 | Não aplicável: nenhum texto real encontrado |
| Chayenne | 2/19 | 3/19 | 0/19 / 1/19 |
| Knightmare | 19/19 | 19/19 | 13/19 / 4/19 |

Chayenne se distingue desses controles no diagnóstico lexical/pontuador,
com caudas `+1` de 0,05 e 0,10. Isso não supera as saídas incoerentes, as
1.323 alternativas encontradas e o limite de busca. Um controle uniforme de
Chayenne também é incompleto. Os 38 controles de Knightmare são incompletos;
suas caudas são 0,70 e 0,25. Nenhum caso incompleto ficou sem testemunha.

A resolução é 1/20; esses números não são probabilidades de tradução correta
nem corrigem o histórico de hipóteses. Para Avar não fabricamos uma pontuação
quando nenhuma leitura existe. A falha também nos controles não demonstra
que Avar foi produzido aleatoriamente.

## Consequência conjunta e próxima hipótese

O [diagnóstico derivado](../results/round48_joint_diagnostic.json) compara todas
as configurações ainda possíveis, incluindo as incompletas. Os conjuntos de
Chayenne e Knightmare são disjuntos. Nas cinco configurações de Chayenne,
Knightmare termina na célula `5`, que emitiria espaço no fim da mensagem,
proibido nesta rodada. Logo, uma tabela compartilhada também é impossível
sob essas regras. É uma consequência dos mesmos resultados, não uma nova
amostra ou evidência estatística independente.

O próximo experimento priorizado permitirá **um espaço codificado final
opcional**, de forma uniforme, e testará uma tabela compartilhada entre
Chayenne e Knightmare. A hipótese acrescenta uma fronteira explícita e
restrições conjuntas, sem escolher palavras desejadas. Primeiro será preciso
qualificar a recuperação de pares de mensagens conhecidas com uma chave
compartilhada e controles equivalentes. O início das mensagens, os espaços
internos e o tratamento dos dois fragmentos serão fixados antes da busca.
Essa extensão ainda não foi executada; não reclassifica os negativos da R48.

## Reprodução

São **71.087 chamadas do solucionador lexical** por execução completa:
23.153 nos positivos, 1.178 nos alvos e 46.756 nos controles. Muitas encerram
imediatamente por domínio vazio. As 223.020 escolhas estruturais incluem
rejeições diretas e células de espaço não observadas agrupadas.

`make round48` audita os dados, as chaves retidas, a seleção e os certificados;
`make round48-full` repete todas as buscas, inclusive os hashes dos conjuntos
de textos encontrados. A implementação independente confirmou todos os
negativos completos dos alvos: além dos domínios vazios, 48 ajustes exigiram
busca com filtragem direta de dicionário, sem os bitsets do solucionador.

A reprodução completa em cópia somente com arquivos públicos confirmou
resultados idênticos e passou nos **408 testes**. As buscas e conferências da
rodada levaram 59,0 segundos nessa repetição. A suíte levou cerca de 22 segundos.
Não houve rede nem mudança dos arquivos copiados. A repetição ocorreu no mesmo
ambiente e não equivale a revisão por pesquisadores externos.

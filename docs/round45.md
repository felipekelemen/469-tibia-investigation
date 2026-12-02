# Rodada 45 — palavras ocultas dentro dos grupos numéricos

**Nenhuma tradução de alta confiança foi encontrada.** A nova busca recupera
bem as letras em controles longos, mas ainda falha nos curtos. Chayenne produz
fragmentos ingleses e uma pontuação relativamente alta; a frase completa,
as alternativas, os controles e a baixa recuperação no perfil curto não
sustentam uma tradução. Esta rodada não prova incompatibilidade de uma família.

## Hipótese executada

Um inteiro decimal representa um bloco de letras em base26, sob uma permutação
desconhecida compartilhada. O bloco pode conter **várias palavras**. A R44
exigia uma palavra por grupo; a R28 permitia segmentação interna, mas apenas
312 alfabetos afins. Aqui buscamos alfabetos arbitrários e divisões internas.

Permanece uma restrição: palavras não atravessam a fronteira original entre
grupos numéricos. Testamos base26 canônica/bijetiva e ambas as direções. O zero
isolado invalida a bijetiva; não foi apagado para fazer Knightmare caber.

O ataque usa dois passos: trocas de letras que preservam a bijeção, otimizadas
por tetragramas; depois, refinamento conjunto com segmentação lexical. Para
cada chave, programação dinâmica encontra a melhor divisão em palavras sob
um modelo de unigramas. Letras não cobertas recebem penalidade e ficam entre
colchetes. Portanto, o programa pode devolver uma aproximação fora do modelo
lexical estrito; essa aproximação não é testemunho de tradução válida.

Cada configuração recebe duas buscas com sementes distintas, cada uma com
32 reinícios de 20.000 propostas, até oito candidatas refinadas e limites
fixos de melhora local. Guardamos as leituras distintas encontradas e
selecionamos a maior pontuação conjunta por letra. **Não é busca exaustiva**;
a contagem de candidatas não mede toda a ambiguidade possível.

O [protocolo](../data/round45_protocol.json),
[fixtures](../data/round45_fixtures.json) e manifesto inicial foram congelados
antes de observar as saídas reais. O pontuador usa quatro obras, separadas
das duas fontes de avaliação. O léxico mantém 122.368 formas CMU, inclusive
nomes e abreviações. Não foram fornecidas frases desejadas ou glosas da lore.

## Recuperação de inglês conhecido

Foram 30 janelas naturais: dez por perfil, de dois autores, sem sobreposição
de posições e sem ocorrência integral nas fontes do modelo. Palavras
adjacentes foram agrupadas, ocultando ao menos uma fronteira em cada janela.
As extensões aproximam os alvos, mas não reproduzem exatamente todos os seus
comprimentos e padrões de repetição. Cada janela aparece sob quatro codecs;
são 120 codificações, **não 120 textos independentes**.

| Perfil | Letras corretas, por configuração¹ | Texto e espaços corretos, por configuração¹ |
| --- | --- | --- |
| Avar, 80–100 letras | 10/10; 8/10; 10/10; 9/10 | 8/10; 6/10; 8/10; 7/10 |
| Chayenne, 31–39 letras | 1/10; 1/10; 1/10; 1/10 | 1/10; 1/10; 1/10; 1/10 |
| Knightmare, 17–23 letras | 0/10; 0/10; 0/10; 1/10 | 0/10; 0/10; 0/10; 1/10 |

¹ Ordem: canônica normal, canônica invertida, bijetiva normal, bijetiva invertida.

Nos longos foram 37/40 ajustes com todas as letras corretas e 29/40 com a
segmentação correta. Esses totais reutilizam dez textos. Mesmo fornecendo a
chave verdadeira ao segmentador para diagnóstico, dois desses dez textos
têm espaços escolhidos incorretamente. Identificar letras e identificar
palavras são problemas distintos neste modelo.

Há duas limitações mensuráveis nos curtos: a busca às vezes não encontra a
chave verdadeira, e o pontuador às vezes prefere uma chave errada. Em 17 dos
40 ajustes do perfil Chayenne e 24 dos 40 do perfil Knightmare, uma saída
incorreta pontua **acima** da chave verdadeira. Aumentar apenas o orçamento
de busca não resolve esse defeito do critério de seleção.

Estas avaliações recebem o codec correto como conhecido; não qualificam a
seleção entre famílias desconhecidas nos textos reais. Um teste inicial com
frase escrita por nós recuperou a frase completa, mas foi apenas verificação
de funcionamento e não integra a avaliação acima.

## Saídas reais, sem correções editoriais

Avar permanece sem mensagem coerente. Sua melhor chave, bijetiva normal,
deixa 15 letras fora da segmentação lexical. Nenhuma das quatro configurações
produziu concordância entre as duas buscas sobre o texto vencedor.

Em Chayenne, a vencedora foi a bijetiva normal:

```text
RU BUT HE COUNTED THROW MANY IS
GS WELL WALK
```

Esta é **saída do otimizador, não tradução**. A cobertura de dicionário é
completa, mas depende de formas como RU e GS e não produz uma mensagem
convincente. A alternativa canônica normal começa com `GAWAIN SHE ALIS FINGER
COLD MU` e termina com `BURST TROOP`; nomes ou palavras evocativas não
autenticam sentido. As duas buscas discordam em todas as quatro configurações.
Todas as candidatas encontradas estão preservadas no artefato público.

Knightmare, na canônica invertida, produz:

```text
SHE | DO | NALE | TIME | THE | [R] | UP
```

As barras indicam as fronteiras numéricas conservadas. Não corrigimos NALE,
não apagamos R e não rearranjamos palavras. Nenhuma mensagem confiável foi
identificada. As duas buscas também discordam nas duas configurações válidas.

Aplicamos cada chave selecionada às outras fontes sem refazer o ajuste.
Símbolos não vistos no texto de descoberta foram mascarados com `?`, evitando
usar letras arbitrárias das partes não determinadas da chave. As transferências
não fornecem confirmação textual. Nenhum livro inteiro foi traduzido ou
tratado como um bloco com enquadramento já demonstrado. Os fragmentos copiados
de Chayenne continuam dependentes dos livros, não validações independentes.

## Controles com a mesma busca

Foram 114 mensagens de controle, 19 por fonte em cada família. Preservamos
comprimentos e repetições originais; o embaralhamento preserva também os
dígitos de cada grupo. O zero isolado permanece. Repetimos toda a seleção de
codec, direção, duas buscas e candidatas em cada controle.

| Fonte | Embaralhados ≥ pontuação real | Uniformes ≥ pontuação real | Caudas com correção +1 |
| --- | ---: | ---: | --- |
| Avar Tar | 8/19 | 5/19 | 0,45; 0,30 |
| Chayenne | 2/19 | 0/19 | 0,15; 0,05 |
| Knightmare | 3/19 | 3/19 | 0,20; 0,20 |

Chayenne merece o registro dessa diferença numérica, mas **0/19 não significa
probabilidade zero**: a resolução é 1/20 e a cauda corrigida é 0,05. O controle
que preserva os dígitos deixa dois casos acima da fala. Não é p-valor semântico,
não corrige todas as hipóteses históricas e não demonstra a autenticidade de
uma frase. A baixa recuperação nos curtos e a discordância entre buscas impedem
promover essa saída a tradução de alta confiança.

## Correção de gravação e reprodução

A primeira execução terminou as 114 mensagens de controle, mas falhou ao
gravar uma contagem NumPy `int64` em JSON. O código, testes, manifesto e log
iniciais foram preservados. A única correção experimental converte essa
contagem para `int`; amostras, solver, pontuadores e orçamento não mudaram.

Reexecutamos o experimento. Os arquivos de qualificação e de textos reais
permaneceram **idênticos byte a byte**. Os números iniciais dos controles não
foram salvos e não podem ser comparados diretamente; o lote foi reproduzido
pelas mesmas sementes e regras. Consulte
[correção](../data/round45_correction.json) e
[conferência](../results/round45_correction_check.json).

A conferência das médias também teve um ajuste documentado: a soma de
`float64` NumPy e a soma de `float` do Python diferiram apenas nos últimos bits.
O verificador passou a usar tolerância absoluta de `1e-12`, preservando o
verificador e manifesto anteriores. Nenhum resultado experimental foi alterado;
as diferenças estão no [registro](../data/round45_audit_correction.json).

O segmentador concordou com todos os cortes em 1.092 cadeias pequenas. As
pontuações nativas são recalculadas em Python; verificamos bijeções, fronteiras,
preservação de letras desconhecidas, determinismo e serialização. Há 1.020
execuções válidas do solucionador na bateria completa: 240 na qualificação,
20 nas falas e 760 nos controles. Isso não é contagem de chaves distintas.

Reprodução: `make round45` confere procedência, chaves, palavras, pontuações e
controles salvos; `make round45-full` repete todas as buscas. Nenhum teste desta
rodada autoriza concluir que não existe tradução.

A reprodução completa em cópia pública passou, assim como os **386 testes**.
A repetição das buscas e conferências desta rodada levou 107,9 segundos;
a suíte levou 21,8 segundos, nesta máquina. Essa repetição no mesmo ambiente
não é uma revisão por pesquisadores externos.

## Próximo experimento priorizado

Resta uma fronteira não testada nesta sequência de ataques: **os espaços entre
números podem delimitar blocos criptográficos, sem delimitar palavras**.
O próximo ataque deve permitir palavras atravessarem esses blocos em Avar e
Knightmare, mantendo uma única permutação e as duas partes de Chayenne como
fontes separadas. Isso retira uma restrição, sem inventar exceções por palavra.
Deve repetir controles com o mesmo esforço e conservar a distinção entre
recuperação de letras, espaços e significado. A rodada seguinte ainda não foi
executada; a pontuação de Chayenne não é motivo para impor uma tradução desejada.

# Rodada 46 — palavras atravessando os blocos numéricos

**Nenhuma tradução confiável foi encontrada.** Retirar a fronteira de palavras
entre números melhora muito a recuperação de inglês conhecido quando os
blocos cortam palavras, mas não revelou uma mensagem coerente nas falas reais.
O aumento da pontuação também ocorre nos controles. A busca é heurística;
não excluímos matematicamente toda a família de cifras.

## Hipótese e execução

Cada grupo continua sendo convertido **separadamente** de decimal para base26,
com uma permutação compartilhada das letras. Depois da conversão, a segmentação
em palavras pode atravessar os antigos espaços. Não concatenamos os dígitos
antes de converter e não invertemos a mensagem inteira: a direção continua
sendo aplicada dentro de cada bloco.

Reutilizamos exatamente os pontuadores, léxico, limites e sementes da R45.
Em cada configuração, executamos duas buscas novas e também reavaliamos todas
as chaves candidatas da R45 sob a regra de fronteiras livres. A seleção toma
a maior pontuação por letra desse conjunto. O mesmo procedimento é aplicado
aos controles, com suas próprias chaves anteriores. Isso aproveita trabalho
anterior sem favorecer apenas os textos reais.

Knightmare conserva o zero como símbolo na base canônica. A base bijetiva
continua inválida para essa entrada. As duas partes de Chayenne permanecem
separadas; seu cálculo é idêntico ao da R45 e seu resultado foi explicitamente
reutilizado, **não contado como uma descoberta ou um ataque novo**.

O [protocolo](../data/round46_protocol.json),
[dados de avaliação](../data/round46_fixtures.json) e
[manifesto](../data/round46_execution_manifest.json) foram fixados antes das
buscas. Não fornecemos uma frase inglesa desejada ao programa.

## Controles positivos com cortes dentro de palavras

Selecionamos 40 janelas naturais, sem sobreposição de posições, em *Silas
Marner* e *North and South*. Essas obras não treinam o pontuador nem integram
a avaliação da R45; já foram usadas em outra frente histórica do projeto.
Não há ocorrência integral das janelas nas fontes do modelo de linguagem.

São 20 janelas de 88 letras e 20 de 19 letras. Os cortes seguem as extensões
dos blocos canônicos de Avar e Knightmare, respectivamente, com 4 a 18 cortes no
interior de palavras por janela. No perfil Knightmare, a escolha da chave garante
que o sexto grupo seja literalmente `0`, sem perder símbolos iniciais.
Essa seleção é condicionada à representação e ao vocabulário; não impõe
todas as repetições ou extensões decimais dos textos reais. No Avar bijetivo,
o texto real tem 86 letras, enquanto os controles conservam 88.

| Perfil / configuração | Letras inteiramente corretas | Palavras e espaços inteiramente corretos | Acerto médio por caractere |
| --- | ---: | ---: | ---: |
| Avar, cada uma das quatro configurações | 17/20 | 13/20 | 99,72% |
| Knightmare, canônica normal | 0/20 | 0/20 | 26,58% |
| Knightmare, canônica invertida | 0/20 | 0/20 | 33,95% |

As versões de cada janela compartilham o mesmo texto. Não tratamos os 120
ajustes como 120 mensagens independentes. A avaliação fornece o codec correto;
não qualifica escolha entre famílias desconhecidas ou interpretação semântica.

Repetimos a R45 nas mesmas entradas como comparação: ela não seleciona
a sequência inteira correta como primeira saída em nenhum ajuste. Esses novos cortes violam a
hipótese de fronteiras da R45; isso **não invalida** os resultados anteriores
obtidos dentro de seu domínio. Mostra que a fronteira assumida pode impedir
uma recuperação que seria possível com outra representação.

Há uma limitação adicional: as duas buscas concordam nos 20 controles longos,
incluindo os três errados. Por exemplo, um texto verdadeiro contém
`BE SURE ... BRING HER UP`; ambas escolheram `BE PURE ... BRING HER US`.
Outro caso troca `DIXON` por `LID ON`. Essas saídas recebem pontuação maior que
a chave verdadeira. São cinco letras erradas em 1.760 por configuração.
**Convergência e alto acerto médio não garantem a tradução de cada palavra.**

## Saídas dos textos reais

Avar seleciona a base bijetiva na direção normal e ainda deixa oito letras
fora da segmentação lexical. O texto mistura fragmentos como `RE OR THE ALL
HIPS` e `BEAK NO WISS DANER`, sem mensagem coerente. As quatro configurações
discordam entre suas duas buscas. A melhora de 1,4824 na pontuação por letra
não se destaca nos controles.

Knightmare seleciona a canônica invertida:

```text
SHE RANDLE TIME THE YOU
```

Na canônica normal, a primeira saída é:

```text
EAST HE MORE LINE AND BY
```

São **saídas do otimizador, não traduções**. Há outras leituras como `USED ON
THE RIVER SELF A`, mas nenhuma estabelece mensagem completa ou significado
verificável na lore. Não corrigimos RANDLE, não completamos frases e não
tratamos EAST ou RIVER como instruções do jogo. Ambas as configurações
canônicas discordam entre as buscas, e o perfil curto não recuperou nenhum
texto verdadeiro integralmente. Em 16/20 e 17/20 casos, respectivamente,
uma chave errada pontuou acima da verdadeira.

As chaves selecionadas foram transferidas sem reajuste para as outras fontes,
mas não forneceram confirmação textual. Símbolos não observados na descoberta
continuam mascarados por `?`; a chave bijetiva de Avar não admite o zero de
Knightmare. Livros e fragmentos copiados não foram usados como falsos testes
semanticamente independentes.

## Comparação pareada com controles

Reutilizamos exatamente 76 mensagens da R45, 19 por fonte e família. Não são
novas amostras independentes. Todas recebem as novas buscas e a reavaliação
de suas próprias chaves antigas. A pontuação considera a seleção completa de
codec, direção, buscas e chaves reaproveitadas.

| Fonte / controle | Pontuação final ≥ real | Ganho sobre a R45 ≥ ganho real |
| --- | ---: | ---: |
| Avar, dígitos embaralhados | 7/19 | 5/19 |
| Avar, dígitos uniformes | 6/19 | 7/19 |
| Knightmare, dígitos embaralhados | 3/19 | 12/19 |
| Knightmare, dígitos uniformes | 5/19 | 16/19 |

As caudas corrigidas por `+1` das pontuações finais são 0,40; 0,35; 0,20 e
0,30. Para os ganhos, 0,30; 0,40; 0,65 e 0,85. A resolução é 1/20. São
diagnósticos do pontuador, não probabilidades de tradução correta nem correção
de todas as tentativas históricas.

Permitir mais cortes **aumenta mecanicamente** a melhor pontuação lexical de
uma chave fixa. Por isso registramos o ganho também nos controles, em vez de
apresentar qualquer aumento como evidência de texto. A recuperação de inglês
conhecido melhora; a evidência de tradução das falas reais não melhorou.

## Verificação e limites

Os testes conferem conversão de cada inteiro, inversão por bloco, preservação
do zero, separação de Chayenne, palavras atravessando cortes, monotonicidade
lexical e reaproveitamento das chaves anteriores. Todas as chaves, pontuações,
segmentações e amostras salvas são recalculadas na auditoria. São 948 chamadas
novas do solucionador: 480 na avaliação pareada, 12 nos alvos e 456 nos controles.
O ajuste histórico das chaves reais/aleatórias da R45 não é contado como novo.

Reprodução: `make round46` audita o material salvo; `make round46-full` repete
as buscas desta rodada. Os controles positivos não reproduzem cada propriedade
do jogo; a heurística não garante ótimo global; o modelo lexical falha em nomes
e contextos; nenhuma dessas limitações autoriza concluir ausência de tradução.

A reprodução completa em cópia pública confirmou os resultados e passou nos
**391 testes**. As buscas e conferências da rodada levaram 110,1 segundos;
a suíte levou 18,5 segundos, nesta máquina. A repetição no mesmo ambiente
não equivale a revisão por pesquisadores externos.

## Próxima hipótese priorizada

As R44–46 não sustentaram leituras locais pela rota de inteiros em base26.
Vamos reduzir sua prioridade e testar um mecanismo diferente sobre os dígitos
brutos: **códigos de um ou dois dígitos por letra, controlados por dígitos de
prefixo**, no estilo *straddling checkerboard*. A segmentação seria determinada
pelos prefixos, e o alfabeto seria descoberto conjuntamente, sem apagar zeros.

A revisão das R20/21 identificou ordinais/ASCII com permutações decimais ou
chave periódica; R23 trata imagens de dígitos em unidades; R42 verifica
compatibilidade de frases fornecidas. Essas investigações não são uma busca
de inglês desconhecido com a regra específica de prefixos proposta aqui.
Antes de executar o novo ataque, confirmar seu alcance frente ao registro
completo, fixar os tratamentos das células extras e das fronteiras e medir
recuperação em positivos comparáveis. A hipótese ainda não foi executada.

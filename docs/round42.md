# Rodada 42 — verificador qualificado e dois negativos com certificados

**As duas frases históricas não cabem em um código fixo não vazio por letra.**
A conclusão é exata para as frases e os números preservados na R41, nesse
modelo. Não encontramos uma tradução de 469 e não demonstramos ausência de
texto. O resultado da missão continua **I — inconclusivo**.

A R41 havia interrompido esses testes porque seus verificadores atingiram o
limite em codificações com solução conhecida. Nesta rodada, um método diferente
passou pela qualificação, completou os dois testes e os **396 controles**.
Uma segunda implementação confirmou os negativos por enumeração de comprimentos
de duas letras e programação dinâmica. Não houve novas consultas web, contato
com terceiros ou alterações nas frases para facilitar o ajuste.

## Pergunta e escopo congelados

O [protocolo](../data/round42_protocol.json) foi registrado antes da nova
implementação. A entrada continua sendo os
[pares alegados da R41](../data/round41_claims.json), não plaintext autenticado.
Cada letra A–Z deve receber uma única cadeia decimal não vazia, concatenada na
ordem do texto. Comprimentos diferentes, imagens iguais para letras diferentes
e sobreposição de prefixos são permitidos. Não há limite arbitrário de 1–3 ou
1–4 dígitos no solver: o comprimento total limita a busca.

A normalização remove apenas espaços dos números; da prosa, conserva A–Z após
converter para maiúsculas. Não remove palavras funcionais nem muda grafias.
Esse detalhe importa: a fonte histórica sobre minotauros admite dispensar
certas palavras, mas não especifica um algoritmo. **Não testamos essa liberdade
adicional**. Também não cobrimos homofonia por ocorrência, transposição,
apagamento, preenchimento, regras contextuais ou códigos de palavras/conceitos.

As duas apresentações de Khundahamar continuam sendo um só par. Sua presença
nos livros locais `12`, `21` e `26` não cria validação independente. O par sobre
minotauros corresponde ao livro `38`. A R41 documenta a procedência e os limites
de autenticação das alegações; esta rodada não altera esses fatos.

## Método novo e qualificação

O [matcher](../scripts/round42_matcher.py) consome imagens já atribuídas nas
duas extremidades. Entre as letras ainda desconhecidas das extremidades,
escolhe a que tem menos imagens candidatas, com desempate determinístico.
Enumera todos os comprimentos permitidos pela conservação do comprimento e
mantém a restrição necessária de ocorrências disjuntas da R41.

A melhoria central é verificar também as ocorrências **internas** das letras
já atribuídas. Para isso, resolve um problema mais permissivo: cada ocorrência
de uma letra ainda desconhecida pode emitir qualquer cadeia não vazia,
independentemente das outras ocorrências. Se nem esse problema mais permissivo
admite o fragmento, a atribuição é impossível no modelo exato. A implementação
usa conjuntos de posições representados por bits. Essa condição não exige que
imagens sejam distintas ou formem um código sem prefixos.

O orçamento permaneceu em **2.000.000 estados por caso**, com limite externo de
120 segundos por etapa. `UNSAT` exige busca completa; orçamento atingido gera
`UNKNOWN`. Nenhum caso desta rodada ficou limitado. A contagem de estados tem
granularidade diferente da busca da R41 e não deve ser usada como razão direta
de velocidade entre os métodos.

| Verificação | Resultado | Independência e alcance |
| --- | --- | --- |
| 60 codificações positivas da R41 | 60 soluções verificadas | Desenvolvimento com dados já vistos, incluindo os casos antes limitados |
| 60 novas codificações | 60 soluções verificadas | 12 frases sintéticas novas, cinco chaves por frase; 56–65 letras por frase |
| 12 casos especiais positivos | 12 soluções verificadas | Vazio, zeros iniciais, colisões, prefixos e imagens longas |
| Todos os padrões de A/B até quatro letras × cadeias de 0/1 até sete dígitos, incluindo vazio | 7.905 concordâncias | Comparação com enumeração independente de todos os cortes |
| Relaxação com atribuições parciais | 300 concordâncias | Comparação com enumeração independente dos cortes, sem igualdade entre ocorrências desconhecidas |

As 132 codificações positivas distintas foram recodificadas a partir das
soluções encontradas. Não são 132 textos ingleses independentes: os lotes
reutilizam frases com chaves diferentes, além dos casos especiais. A
qualificação testa **compatibilidade de uma frase fornecida**, não descoberta
do inglês, unicidade da chave ou transferência para mensagens sem plaintext.
Os testes pequenos não constituem uma prova universal da implementação.

O [protocolo de qualificação](../data/round42_qualification_protocol.json), as
[fixtures](../data/round42_fixtures.json) e os resultados de
[desenvolvimento](../results/round42_development.json) e
[qualificação](../results/round42_qualification.json) foram preservados.
Os casos novos foram congelados antes da execução; os dados reais só foram
avaliados depois da aprovação.

## Resultado das frases e dos controles

| Par alegado | Letras / dígitos | Resultado completo |
| --- | ---: | --- |
| Khundahamar, frase que começa com `Forgotten through ages` | 62 / 137 | `UNSAT`, três estados de busca |
| Minotauros, forma curta que começa com `Minotaurs are threat` | 66 / 134 | `UNSAT`, três estados de busca |

Foi preservado o plano de controles da R41: semente `4146902`, 99 embaralhamentos
dos dígitos e 99 cadeias uniformes do mesmo comprimento para cada par. O primeiro
grupo conserva exatamente a frequência de cada dígito. Duplicatas não seriam
descartadas e casos limitados seriam mantidos como inconclusivos.

**Os 396 controles também deram `UNSAT`, sem limites de busca.** Nenhum ultrapassou
nove estados. Portanto, os pares reais não mostram uma compatibilidade especial
com suas frases nesse teste. Isso não é um p-valor semântico nem evidência de
que os números originais foram produzidos sem texto. A família condicional é
restritiva: negativos em controles não identificam a origem do corpus.

Entradas e saídas completas:
[fixtures dos pares e controles](../data/round42_claim_fixtures.json) e
[resultados](../results/round42_claims.json).

## Certificados independentes para os dois negativos

Depois de observar os resultados, congelamos um
[protocolo explicativo](../data/round42_certificate_protocol.json). Essa etapa
é posterior à descoberta dos negativos, não validação semântica cega. Sua
finalidade é conferir as exclusões sem depender das podas, escolha de direção
ou operações de bits do matcher.

Para Khundahamar, o texto termina em `NE`. A letra E aparece sete vezes e N,
quatro. Se seus comprimentos forem `e` e `n`, ambos positivos, a conservação
de comprimento exige:

```text
7(e − 1) + 4(n − 1) ≤ 137 − 62 = 75
```

Existem **117 pares inteiros positivos** que satisfazem essa condição. Cada par
fixa as imagens de E e N pelos últimos dígitos. Para minotauros, o início `MI`
e as frequências de M e I fornecem:

```text
3(m − 1) + 5(i − 1) ≤ 134 − 66 = 68
```

São **175 pares**. Cada um fixa as duas imagens pelos primeiros dígitos.
Não escolhemos somente comprimentos curtos ou imagens que parecessem promissoras.

Uma [implementação separada](../scripts/round42_certificates.py) constrói uma
tabela booleana de posições para cada atribuição. As outras letras recebem a
mesma liberdade ampliada: **cada ocorrência pode emitir qualquer cadeia não
vazia**. Se uma codificação fixa existisse, necessariamente passaria por essa
tabela para algum par de comprimentos. **Nenhum dos 292 pares passa.** Assim,
não depende de acertar as imagens das demais letras para excluir o modelo.

Essa tabela foi comparada com o oráculo dos mesmos 300 casos pequenos já
declarados; eles não são contados como 300 novos casos independentes. Também
aceitou as imagens verdadeiras das extremidades das 72 codificações novas e
especiais, em ambas as direções: 144 verificações. Os
[certificados completos](../results/round42_certificates.json) incluem todos
os pares de comprimentos e suas imagens, sem sobreviventes omitidos.

## Disposição das hipóteses e próximos passos

- **H145:** o novo verificador passou no critério finito de qualificação para
  compatibilidade; isso não o qualifica como tradutor.
- **H146:** a explicação por imagens fixas não vazias de letras está excluída
  para essas duas frases exatas e seus números, com certificados independentes
  entre implementações internas.
- **H147:** os controles não fornecem distinção semântica favorável às alegações.

A etapa condicional deixada pendente na R41 está concluída. Não é necessário
aumentar o orçamento ou procurar outras chaves nessa mesma família para esses
dois pares. Não concluímos fraude histórica nem rejeição de todo mecanismo
possível associado às frases.

Avar Tar, Knightmare e Chayenne permanecem prioritários, mas sem novo
plaintext autenticado ou decodificador. Nenhum ajuste às suas mensagens foi
feito nesta rodada. `3478`, BEHOLDER/BONELORD e as matrizes de Hellgate não
ganharam novas evidências; as exclusões anteriores mantêm seus escopos.

O verificador agora pode ser reutilizado para um par completo e um modelo
compatível explicitamente definidos. Para avançar na tradução, a prioridade
continua sendo obter um mecanismo operacional ou material primário que vincule
números e significado, especialmente nas mensagens dos NPCs. Códigos por
palavras/conceitos e sistemas com escolhas por ocorrência permanecem abertos,
sem uma nova regra específica favorecida pelos resultados desta rodada.

## Reprodução

```sh
make round42
make round42-full
python scripts/check_round42_publication.py
```

O primeiro comando confere hashes, regeneração das fixtures, resultados e
certificados. O segundo repete desenvolvimento, qualificação, pares reais,
controles e certificados. Nenhum precisa de rede ou capturas privadas.
Protocolos e scripts congelados são vinculados por manifestos SHA-256.
A reprodução pública é uma cópia de arquivos no mesmo ambiente, não revisão
por terceiro ou uma instalação independente do sistema operacional.

O [replay público](../results/round42_clean_replay.json) passou nos quatro
comandos: encerramento v3, publicação R41, repetição integral R42 e **365 testes
automatizados**. Os 1.154 arquivos do snapshot permaneceram intactos. Todos os
resultados experimentais e certificados coincidiram com os registros originais.
O manifesto de publicação posterior vincula este relatório final e os logs.

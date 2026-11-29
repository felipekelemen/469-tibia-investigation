# Rodada 39 — origem de 345/knowledge e teste numérico do código Culper

Data de execução: 29 de novembro de 2026, UTC. Rodada suplementar após o
encerramento inconclusivo do ciclo v3. **Nenhuma tradução de 469 foi obtida.**

Encontramos uma ilustração histórica que associa exatamente `345 → knowledge`.
Isso fornece uma possível procedência para o exemplo citado no fórum em 2012,
mas **não recupera a imagem daquele post nem autentica uma palavra em Tibia**.
O teste numérico da faixa do código histórico também não fornece uma leitura
completa de Knightmare, Avar Tar ou Chayenne em inglês.

## O que foi demonstrado e o que permanece aberto

| Observação | Evidência e limite |
|---|---|
| Uma ilustração do código de Washington/Tallmadge contém `345 → knowledge` | PDF da CMU, página 26, baixado, renderizado e inspecionado visualmente. Sem referência a Tibia. |
| A transcrição institucional de Mount Vernon contém `345 → know` | Entrada delimitada no trecho da tabela recuperado. Não foi alterada para coincidir com a ilustração. |
| O comentário indexado de 2012 associa 345 a Knowledge e cita um exemplo de Elminster | O corpo completo e o endereço da imagem continuam indisponíveis. Não demonstramos que se trata da ilustração da CMU. |
| O código Culper usa números para palavras, nomes e lugares | A apresentação institucional descreve 763 códigos. As instruções também incluem letras e marcas especiais; não são apenas uma sequência livre de dígitos. |
| Uma relação autoral entre Culper e 469 | **Não estabelecida.** Nenhuma nova correspondência inglês–469 autenticada. |

Fontes centrais:

- [Ilustração no PDF da CMU, página 26](https://www.cs.cmu.edu/~16385/s17/Slides/8.2_Bag_of_Visual_Words.pdf#page=26).
- [Tabela do código Culper em Mount Vernon](https://www.mountvernon.org/george-washington/the-revolutionary-war/spying-and-espionage/the-culper-code-book).
- [Apresentação da fonte primária e instruções](https://www.mountvernon.org/education/primary-source-collections/primary-source-collections/article/culper-code-book).
- [Discussão de 2012 no TibiaBR](https://forums.tibiabr.com/threads/444776-Misterios-de-Knightmare/page4).

O diretório `s17` do PDF não comprova disponibilidade anterior a 2012. Os arquivos
consultados no Commons têm datas posteriores e também não identificam o anexo
antigo. A diferença `know`/`knowledge` permanece explícita: não inferimos uma regra
que converta uma na outra. As instruções históricas sobre flexões não autenticam
essa substituição nem sua aplicação em Tibia.

## Busca com limites registrados

Foram executadas **12 consultas textuais, duas de imagens, 15 operações de página
e nove GETs diretos**. A contagem inclui falhas, repetições e uma captura de PDF que
expirou. O download convencional seguido de renderização local funcionou.
Nenhuma das 12 consultas repete literalmente as 95 consultas inventariadas nas
rodadas anteriores; isso não significa independência semântica entre buscas.

Quatro consultas CDX retornaram listas vazias. Isso vale para aqueles pedidos,
não prova que o fórum nunca foi arquivado. As duas consultas à API pública da
Wikipedia para revisões anteriores ao post retornaram 403. Não contornamos bloqueios
nem contatamos terceiros. A busca foi encerrada dentro dos limites; a identidade
do anexo permanece uma lacuna.

O [catálogo de fontes](../data/round39_sources.json), o
[registro de descoberta](../data/round39_discovery_log.json) e o
[registro visual](../data/round39_visual_record.json) distinguem leitura direta,
trecho indexado, inferência e acesso malsucedido. PDFs, imagens e páginas completas
ficam fora da publicação. Seus hashes vinculam os arquivos capturados, mas não
substituem uma revisão humana das fontes.

## Experimento executado

Após a recuperação das fontes, congelamos um
[protocolo numérico](../data/round39_structural_protocol.json), antes dos cálculos.
Ele usa todos os inteiros de **1 a 763**, na escrita decimal canônica, como uma
faixa permissiva. A transcrição completa não foi recuperada e contém entradas
incertas; portanto **não criamos um dicionário inglês completo**.

Foram comparadas duas regras fixas:

1. Cada grupo numérico fornecido deve ser um único código de 1 a 763.
2. Cada grupo pode ser cortado em códigos desse intervalo, sem apagar dígitos
   ou cruzar espaços. Contamos todas as decomposições por programação dinâmica.

A segunda regra é um diagnóstico explicitamente relaxado, não uma instrução
histórica recuperada nem um algoritmo descoberto para 469. As contagens permitem
escolhas de cortes por ocorrência; não contam chaves, mensagens inglesas distintas
ou traduções. O `0` isolado não é código. Não removemos zeros, não os transformamos
em letras e não acrescentamos deslocamentos ou matrizes para reparar falhas.

| Fonte prioritária | Um código por grupo | Decomposições com cortes internos |
|---|---:|---:|
| Knightmare | Incompatível | 0 — o grupo `0` impede a mensagem completa |
| Avar Tar | Incompatível | 1.596.099.519.147.524.751.360 |
| Chayenne, parte 1 | Incompatível | 96.069.645 |
| Chayenne, parte 2 | Incompatível | 662 |

Entre os **15 registros canônicos**, apenas o fragmento `1` passa pela primeira
regra; 11 passam pela segunda. Há repetições e fontes compartilhadas: esses números
não representam 15 testemunhos independentes. `3478` está fora do intervalo como
código único; admite sete cortes, sem identificação demonstrada com BEHOLDER ou
BONELORD. Nenhuma evidência nova altera os resultados anteriores sobre Hellgate.

## Controles e qualificação

Para cada registro prioritário, foram gerados 99 controles por família, preservando
os comprimentos e espaços. O embaralhamento conserva os dígitos de cada grupo e
trata grupos repetidos de modo consistente. O outro controle sorteia dígitos
uniformes. Duplicatas são mantidas; as duas partes de Chayenne compartilham origem.

| Registro | Embaralhamentos decomponíveis / 99 | Dígitos uniformes decomponíveis / 99 |
|---|---:|---:|
| Avar Tar | 24 | 8 |
| Knightmare | 0 | 40 |
| Chayenne, parte 1 | 95 | 79 |
| Chayenne, parte 2 | 92 | 89 |

No total, **427/792 controles** admitem cortes. Todos falham na regra de um código
por grupo. O zero permanece nos embaralhamentos de Knightmare, explicando sua
incompatibilidade nessa família. A decomposição numérica por si só não demonstra
inglês; não calculamos p-valor nem escolhemos uma leitura por plausibilidade de lore.

A contagem por programação dinâmica concordou com uma implementação separada que
enumera todos os conjuntos de cortes em **200 sequências** de até dez dígitos.
Quatro controles numéricos positivos conhecidos foram preservados. Os testes
automatizados também verificam limites, zeros e proibição de atravessar espaços.
Isso qualifica a contagem, **não um tradutor**.

Todos os textos usados já eram conhecidos. Esta rodada não cria um conjunto de
validação semântica independente nem afirma generalização. Os
[resultados completos](../results/round39_numeric_compatibility.json) incluem os
15 registros, os 792 controles e as verificações numéricas.

## Decisão e próximo passo

**H138:** associação histórica confirmada; procedência exata do anexo de Tibia
não demonstrada. **H139:** transferência numérica direta do intervalo Culper
incompatível com as mensagens prioritárias; relaxar cortes traz ambiguidade e
ainda não cobre Knightmare. Isso não refuta todos os códigos de palavras nem
prova que 469 seja decoração sem texto.

Encerramos esta transferência direta de Culper. A investigação de procedência
só deve reabrir com o endereço do anexo original, cópia datada que o identifique
ou declaração primária que o relacione a 469. Uma coincidência em 345 não basta.
Outro mecanismo de decodificação precisa de especificação e qualificação próprias
antes de novos ajustes aos textos prioritários. O ciclo v3 continua encerrado com
**I — inconclusivo**, sem nova candidata semântica.

Reprodução offline: `make round39`. Conferência adicional das capturas locais,
se disponíveis: `python scripts/run_round39.py --check-private`.
O replay público é executado por `scripts/round39_clean_replay.py`; seu resultado,
logs e manifesto são verificados por `scripts/check_round39_publication.py`.

Reprodução concluída: **344 testes passaram**; os 1040 arquivos
da cópia pública permaneceram intactos. Todos os novos resultados numéricos
foram recalculados; as auditorias do encerramento v3 e da R38 também passaram.
A cópia usou a mesma máquina, sem rede ou capturas privadas; não constitui
revisão por uma instituição independente.

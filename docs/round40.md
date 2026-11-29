# Rodada 40 — reprodução de uma alegação de tradução por Hellgate

29 de novembro de 2026, UTC. **A proposta publicada na issue 18 de s2ward/469
não produz as traduções que lhe foram atribuídas.** Sua suposta matriz inversa
também é incompatível com as duas matrizes de Hellgate fornecidas ao projeto.
Este é um negativo verificável para essa proposta, não para toda cifra matricial
ou para a existência de texto em 469. A missão continua **I — inconclusiva**.

## Fonte selecionada e limites da busca

A [issue 18, aberta em abril de 2023](https://github.com/s2ward/469/issues/18),
apresenta uma possível tradução de Avar Tar e atribui a Knightmare a frase
**“EYE OF THE BEHOLDER!”**. Publica código Python e recebe um comentário com
outra versão. O autor também informa ter pedido ao modelo que fizesse
`46781` resultar em `BEHOLDER`. Essa correspondência é uma condição imposta
à geração da resposta, não um significado independente descoberto.

O GitHub forneceu o corpo da issue e seus quatro comentários. Baixamos e
inspecionamos visualmente as quatro imagens anexadas, que contêm outras
respostas de chat. Capturas de chat não comprovam execução de código ou
autoria de CipSoft. O estado fechado da issue também não valida a solução.

O [protocolo de aquisição](../data/round40_protocol.json) foi fixado antes de
**12 consultas textuais**, duas leituras web, duas leituras pelo conector GitHub
e quatro downloads de imagens. A leitura direta do fórum antigo falhou com 403.
Algumas consultas amplas retornaram muitos resultados irrelevantes; mantivemos
isso no registro, sem apresentar a busca como um levantamento exaustivo.

Outras pistas foram classificadas sem lhes inventar um algoritmo:

- [Alegação antiga sobre Khundahamar](https://forums.tibiabr.com/threads/61176-linguagem-dos-behloders-decifrada): trecho indexado, nenhuma regra completa recuperada. A contestação por participantes não é prova de fraude.
- [Pergunta sobre semiprimos e RSA](https://www.reddit.com/r/cryptography/comments/lmbjfk/squarefree_semi_primes_in_a_cypher_text_is/): sem expoente, módulo ou serialização especificados; não fornece um decoder executável.
- As propostas de morfologia de Avar Tar e os codebooks dos repositórios iniciais já haviam sido examinados na R24. Os trechos recuperados não acrescentaram regras novas que justificassem repeti-los.

O [catálogo](../data/round40_sources.json) e o
[diário](../data/round40_discovery_log.json) preservam essas distinções. Não houve
mensagens a terceiros. O próximo protocolo foi congelado após a leitura da
proposta e antes de executar seus mecanismos; não é uma descoberta cega.

## A suposta inversa não é inversa

A matriz numérica publicada como inversa é:

```text
-1  1  1  0
 1 -2 -1  2
 0  1  0 -1
-1  2  0  1
```

Chamando-a de B, calculamos AB e BA para cada uma das matrizes antiga e
posterior de Hellgate. Nenhum produto é a identidade. Mais precisamente:

| Matriz A | MDC das entradas de AB−I | MDC das entradas de BA−I |
|---|---:|---:|
| Antiga | 1 | 1 |
| Posterior | 1 | 1 |

Para que um produto fosse identidade módulo m, todas as entradas de sua
diferença com I teriam de ser divisíveis por m. MDC 1 exclui **todo módulo
inteiro m≥2**, para esses pares exatos de matrizes. Não é necessário tentar
centenas de módulos. Duas implementações conferem os produtos; controles
com inversas inteiras conhecidas passam em ambas as ordens.

Isso não refuta outra matriz, permutação ou transformação composta. Também
não resolve a medição histórica das pilhas ou a data de sua mudança.

## O que os scripts realmente fazem

Executamos os dois blocos de código completos, sem consertar o algoritmo,
em subprocessos limitados. Depois conferimos suas saídas com implementações
públicas das operações descritas. Os hashes dos blocos estão em
[round40_code_sources.json](../data/round40_code_sources.json); o código-fonte
externo e as imagens integrais permanecem nas capturas privadas.

| Versão | Resultado literal para Knightmare |
|---|---|
| Código original | Interrompe com `ValueError` ao tentar converter `!` em inteiro |
| Código do comentário | Produz caracteres e repetições de `AAAA`; não produz a frase alegada |

Como diagnóstico separado e previamente declarado, removemos apenas a
pontuação de cada grupo, preservando os espaços. O original então produz:

```text
:S@J B9@O 1`J@ 9NCO <N@I AAAA BA@D
```

Logo, o problema não se resume à pontuação. Nas quatro combinações de versão
e representação, nenhuma reproduz a alegação de Knightmare.

O código original transforma cada grupo em um vetor de **quatro dígitos**:
completa grupos curtos com zeros e descarta o restante dos grupos longos.
Por exemplo, `46781` e `46789` dão igualmente `;P?N`; `46781` não produz
BEHOLDER. Para as duas partes de Chayenne, as saídas são `<NAD` e `?@AN`,
após descartar respectivamente 32 e 9 dígitos. Isso não é leitura do conteúdo
integral desses textos.

A versão do comentário muda a unidade: lê cada grupo como um inteiro único.
Sua transformação, nos casos que cabem no tipo inteiro usado, reduz-se a
`(−n,n,n,0)`, seguida de módulo 128 e soma 65 antes de gerar caracteres.
Assim, depende apenas de `n mod128`, e `3478` e `3606` produzem a mesma saída.
A primeira parte de Chayenne causa `OverflowError` na conversão para o inteiro
nativo de 64 bits. O módulo 128 é aplicado depois dessa conversão; não corrige
o estouro. Tokens com pontuação podem ser silenciosamente descartados e
convertidos no bloco `AAAA`.

Não introduzimos módulo 26, segmentação nova, palavras adicionais ou outra
matriz para obter inglês. As colisões demonstram perda de informação nesses
procedimentos, sem provar que o jogo inteiro foi gerado sem texto.

## Conferência das imagens, incluindo 5×5

A primeira imagem apresenta `[2,9,6,3]` e a matriz posterior, atribuindo-lhes
o resultado `[2,6,8,1]`. A disposição mostrada, vetor 4×1 à esquerda da matriz 4×4,
não define uma multiplicação válida. Conferindo as duas orientações usuais:

- Matriz vezes vetor-coluna: **[20,68,38,71]**.
- Vetor-linha vezes matriz: **[29,53,83,20]**.

Nenhuma coincide com o resultado exibido. Não foi fornecido um mapeamento
completo que justificasse a conversão adicional para inglês.

As imagens seguintes chamam o procedimento de cifra Nihilista e exibem uma
grade 5×5. Atribuem `34 → G` e `78 → A`, terminando com outra frase inglesa.
Testamos literalmente as coordenadas com índices iniciados em 0 ou 1 e nas
duas ordens linha/coluna: **34 não resulta em G em nenhuma das quatro
convenções; 78 está fora da grade em todas**. Os 25 elementos da grade passam
pelos controles positivos de indexação em cada convenção.

Essa verificação não é uma busca sobre toda a família Nihilista. As etapas
anteriores entre os dígitos e os supostos símbolos intermediários continuam
sem especificação suficiente; não preenchemos as lacunas.

## Controles, qualificação e alcance

A implementação NumPy e uma implementação escalar independente concordam
em **426 avaliações**: 200 tokens aleatórios, nove casos de borda e quatro
vetores unitários, em duas versões. A comparação inclui resultados e classes
de exceção. O ambiente e o escopo de inteiros de 64 bits são registrados.

Foram gerados **792 controles**: 99 embaralhamentos e 99 sequências de dígitos
uniformes para cada um dos quatro registros prioritários. Todos preservam
comprimentos de grupos; os embaralhamentos preservam seus histogramas e
tratam repetições consistentemente. As partes de Chayenne não são fontes
independentes. Cada controle foi avaliado pelas duas versões:

| Versão | Avaliações concluídas | Exceções |
|---|---:|---:|
| Original, com grupos somente numéricos | 792 | 0 |
| Comentário | 594 | 198 estouros, todos na primeira parte de Chayenne |

Alguns controles curtos contêm apenas letras A–Z, e um embaralhamento conserva
a saída da primeira parte de Chayenne no original. Nenhum desses fatos é
evidência de significado: o código descarta dígitos e comprime inteiros em
poucos caracteres. As métricas são descritivas, sem teste de fluência ou
p-valor. Não escolhemos palavras pela lore.

Os [resultados completos](../results/round40_mechanical_audit.json) incluem
os 16 casos reais de diagnóstico, os 792 controles, certificados e comparações.
O [registro de execução literal](../results/round40_exact_source_runs.json)
preserva o erro e os caracteres emitidos pelos dois scripts publicados.
Os textos reais já estavam expostos; não houve validação semântica reservada.

## Decisão e reprodução

**H140:** a inversa e os scripts da issue 18 não sustentam as traduções
atribuídas. **H141:** as operações matriciais e coordenadas exibidas nas
imagens não reproduzem seus resultados alegados. Essas duas propostas ficam
encerradas em seus escopos explícitos.

O resultado não reabre M1 nem altera a conclusão global. A próxima aquisição
útil é uma regra completa ou fonte primária para as alegações ainda sem
procedência, não ajustes livres desta proposta já contradita.

Reprodução pública offline: `make round40`. Conferência opcional dos corpos
capturados e reexecução dos scripts exatos, quando disponíveis:
`python scripts/run_round40.py --check-private`.
O replay público verifica as implementações e os registros publicados; sem
as capturas privadas, não reexecuta os blocos externos originais nem autentica
as fontes por si só. A conferência final está em
`scripts/check_round40_publication.py`.

Reprodução pública concluída: **350 testes passaram**, com 1071
arquivos da cópia preservados e todos os novos resultados recalculados.
As auditorias do encerramento v3 e da publicação R39 também passaram.
É uma cópia na mesma máquina, sem rede; não constitui revisão externa.

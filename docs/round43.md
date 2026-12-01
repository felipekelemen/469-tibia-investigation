# Rodada 43 — Avar Tar, o fator 13 e revisão das fontes

**Resultado: as quatro divisões por 13 estão corretas, mas não demonstram uma
codificação nem justificam a tradução proposta.** A comparação foi executada
com 2.997 controles, preservando diferentes propriedades do poema e repetindo
a busca entre todos os divisores de 2 a 100. Nenhuma tradução candidata foi
promovida. A missão permanece **I — inconclusiva**.

O [protocolo inicial](../data/round43_protocol.json) priorizou lacunas de
procedência e regras publicadas para Avar Tar, Knightmare e Chayenne. A busca
recuperou uma alegação aritmética suficientemente definida para teste, mas
nenhum decodificador completo. O
[protocolo experimental adicional](../data/round43_experiment_protocol.json)
foi congelado após ler a alegação e a crítica já existente, antes dos cálculos.
É uma auditoria da alegação; não um ajuste novo de inglês aos números.

## Fontes e atribuições

Foram **seis consultas, quatro operações de página e nenhum GET direto novo**.
Não houve repetição literal das 133 consultas inventariadas anteriormente.
Três entrevistas preservadas na R32 foram relidas integralmente em seus
corpos extraídos, ampliando a antiga busca por termos. Releitura não significa
nova publicação ou evidência independente.

| Fonte | Resultado da leitura | Limite |
| --- | --- | --- |
| [TibiaNews, entrevista de Knightmare com data exibida de 18/05/2004](https://web.archive.org/web/20111105153731/http://www.tibianews.net/component/content/article/83-interviews/682-interview-with-cipsoft-knightmare.html) | Discute edição de mapas, NPCs, ambientação e rumores | Comentários gerais sobre cenário não estabelecem origem sem texto para 469; captura de 2011 |
| [TibiaNews, unScripted, data exibida de 01/09/2005](https://web.archive.org/web/20110820173042/http://www.tibianews.net/component/content/article/87-old-articles/618-inside-tibia-knightmare-unscripted.html) | Dez perguntas sobre exploração, quests e produção de conteúdo | Quest incompleta ou aparente não equivale a linguagem sem significado; captura de 2011 |
| [Rookie, 5 Questions to Knightmare, página atribuída a 2016](https://web.archive.org/web/20190302203457/https://rookie.com.pl/Thread-5-Questions-to-Knightmare) | Contexto de Rookgaard e design do jogo | Nenhuma regra de codificação ou par número–inglês; captura de 2019 |
| [Portal Tibia, artigo da entrevista de Chayenne](https://portaltibia.com.br/pt/entrevista-com-chayenne-lider-do-time-de-content-management-da-cipsoft/) | Confirma os dois fragmentos numéricos já conhecidos | Mesmo evento de 15/05/2009 publicado no fórum; sem tradução, não é validação independente |
| [Torg, tópico de Hellgate, página 2](https://torg.pl/tibia/265100-hellgates-library-469-spoilery-2.html) | Trecho indexado atribui a Knightmare uma dica sobre números primos | Leitura completa bloqueada por 403; nenhum original autoral recuperado |

Nenhuma das três entrevistas antigas fornece um procedimento para decodificar
469. A referência indexada a primos continua uma atribuição comunitária sem
fonte original recuperada. Suas repetições em outras páginas não resolvem isso.
Também não encontramos uma declaração específica e autenticada de que os
números foram criados sem mensagem textual.

O [catálogo](../data/round43_sources.json), o
[registro de aquisição](../data/round43_discovery_log.json) e a
[inspeção das capturas antigas](../data/round43_cached_review.json) preservam
URLs, escopos, hashes e limites. Datas exibidas, timestamps de arquivo e data
de leitura são tratados separadamente. Corpos completos ficam em armazenamento
local ignorado pelo Git; a auditoria pública não depende deles.

## A alegação sobre Avar Tar

A [discussão 2 de arturoornelasb](https://github.com/arturoornelasb/tibia-bonelord-469-cipher/discussions/2),
já identificada na R24, relaciona grupos repetidos, divisibilidade por 13 e
deslocamentos a partir de `49 × 13`. Propõe um hino ligado aos olhos dos bonelords,
incluindo a leitura **“Behold the greatness”**. Esse inglês é uma alegação da
fonte, não uma saída dos nossos algoritmos.

O mantenedor já contesta a interpretação na mesma discussão. Reproduzimos os
pontos aritméticos e acrescentamos controles explícitos; não apresentamos essa
contestação anterior como descoberta nossa. Nenhuma das duas opiniões serve
como confirmação do significado original de Tibia.

O poema foi mantido com os mesmos 20 grupos, inclusive `4378`. “Grupo” descreve
a separação transcrita; não pressupomos que cada grupo seja uma palavra.

| Posição, contando a partir de 1 | Número | Divisão exata |
| --- | ---: | ---: |
| 4 | 3222011 | 13 × 247847 |
| 13 | 72683 | 13 × 5591 |
| 14 | 149630 | 13 × 11510 |
| 20 | 2953639 | 13 × 227203 |

Conferimos toda a faixa publicada, **2–100**, e não apenas 13. Os divisores 2 e
3 dividem oito e sete grupos, respectivamente; a comparação dessas contagens
brutas sozinha não é um teste de excepcionalidade, pois as taxas esperadas
diferem entre divisores.

## Controles e seleção entre divisores

Congelamos três ensembles de **999 amostras cada**, com semente `4346901`:

- **Reordenar grupos:** conserva os 20 números completos e suas multiplicidades;
  muda somente as posições.
- **Embaralhar dígitos dentro dos grupos:** conserva os comprimentos e os
  multiconjuntos de dígitos de cada posição. Um grupo repetido recebe a mesma
  transformação em suas ocorrências.
- **Dígitos uniformes com os mesmos comprimentos:** conserva também a igualdade
  entre grupos repetidos, gerando novos dígitos.

Nos dois últimos ensembles, o primeiro dígito continua diferente de zero e
grupos originalmente distintos continuam distintos. Amostras completas repetidas
entre sorteios não são removidas. Assim, os dois `677` não viram duas observações
independentes por conveniência. Cada amostra foi examinada nos 99 divisores.

| Controle | Pelo menos 4 múltiplos de 13 | Mesmo requisito e 13º grupo múltiplo de 13 | Algum divisor com pelo menos 4 múltiplos e posição própria divisível |
| --- | ---: | ---: | ---: |
| Reordenar grupos | 999/999 | 182/999 | 699/999 |
| Embaralhar dígitos preservando repetições | 205/999 | 24/999 | 999/999 |
| Uniforme com comprimentos e repetições | 57/999 | 10/999 | 847/999 |

Na última coluna, só divisores até 20 podem satisfazer a condição de posição,
porque o poema tem 20 grupos. O resultado 999/999 do embaralhamento tem uma
explicação simples: a divisibilidade por 3 é conservada pela soma dos dígitos,
inclusive no terceiro grupo. Essa coluna mostra o efeito de permitir a escolha
do divisor; não é uma prova de que o poema foi gerado aleatoriamente.

Há uma conclusão exata, independente da simulação: mantendo os 20 números e
reordenando-os uniformemente, a chance de o 13º ser um dos quatro múltiplos de
13 é **4/20 = 20%**. Condicionada aos números observados, a assinatura de posição
não elimina coincidência.

Também usamos uma comparação que considera a taxa nominal diferente de cada
divisor. A pontuação congelada foi
`(C_d − 20/d) / sqrt((20/d)(1 − 1/d))`, onde `C_d` é a contagem. Ela serve como
**critério de ordenação**, sem pressupor distribuição normal ou binomial dos
grupos. O maior valor entre os 99 divisores de cada controle foi comparado à
pontuação observada para 13, aproximadamente 2,066.

Essa pontuação foi alcançada ou superada em **936/999** controles que embaralham
dígitos e **937/999** controles uniformes. No próprio poema, 13 tampouco maximiza
o critério. Não promovemos outro divisor a hipótese de tradução depois de ver
esse resultado.

As frações isoladas de 24/999 e 10/999 também estão registradas; não são omitidas
por serem menores. Elas tratam 13 e sua posição como fixados, enquanto a proposta
relata uma busca entre muitos divisores. Os controles repetem essa seleção local,
mas **não corrigem todo o histórico de hipóteses comunitárias**. Não há p-valor
de tradução nem identificação do processo original de criação do poema.
Os resultados completos incluem intervalos de Wilson de 95% para as proporções
simuladas, não para a probabilidade de 469 ter significado.

## Outras operações e o inglês proposto

`49 × 13 = 637`, `639 = 637 + 2` e `677 = 637 + 40` são igualdades corretas.
Sem uma regra que determine os deslocamentos antes de conhecer os números,
`x = 637 + (x − 637)` serve para qualquer alvo. Essas igualdades não determinam
palavras inglesas.

Sob concatenação comum, os códigos `01` e `11` produzem **`0111`**, não `011`.
Obter `011` exige uma sobreposição ou outra etapa que a regra citada não
especifica. Isso limita essa justificativa literal do sufixo; não exclui todo
sistema que possa permitir sobreposição ou supressão de caracteres.

As repetições de números são observações legítimas. Atribuir-lhes olhos,
grandeza ou conhecimento exige uma correspondência verificável adicional.
Não foi recuperada uma regra operacional que gere o hino inglês proposto ou
traduza mensagens novas. Portanto, **nenhuma candidata foi promovida**.

## Implementação, correção e reprodução

A aritmética foi conferida por inteiros de precisão arbitrária e por restos
calculados dígito a dígito. A qualificação inclui 100 cadeias de até 200 dígitos
contra os 99 divisores e 30 controles com contagens conhecidas de 0, 4 ou 20
múltiplos de 13. A conferência independente da divisibilidade também percorreu
todas as células reais e dos controles. Esses testes validam cálculo, não
tradução nem independência semântica dos dados.

Um teste detectou um defeito de arredondamento: o limite superior de Wilson,
com 999 sucessos em 999 tentativas, aparecia como `0,9999999999999998`.
Fixamos os extremos em 0 ou 1 nos casos correspondentes. A
[correção](../data/round43_correction.json) preserva os scripts e o manifesto
iniciais. A [comparação](../results/round43_correction_check.json) confirma que
somente três extremos dos intervalos registrados mudaram; amostras, contagens
e pontuações permaneceram idênticas.

O resultado público usa um formato compacto, mantendo **todas as 2.997 amostras
e todas as 99 contagens por amostra**. Posições e pontuações redundantes são
recalculáveis a partir dos números. O arquivo inicial completo de aproximadamente
59 MiB fica local e ignorado, com hash registrado; não é necessário ao replay.

```sh
make round43
make round43-full
python scripts/check_round43_publication.py
```

Resultados: [aritmética e controles](../results/round43_arithmetic.json),
[resumo legível](../results/round43_arithmetic.log) e
[progresso](../data/plan_progress_round43.json). A conferência opcional de capturas
usa `python scripts/run_round43.py --check-private`.

**H148:** nenhuma nova regra ou glosa autoral foi obtida na revisão limitada.
**H149:** a aritmética publicada foi reproduzida; a justificativa literal do
sufixo falha e a derivação semântica continua ausente. **H150:** os controles
não sustentam a alegação de eliminar coincidência por meio do fator 13.

A hipótese de 13 como prova suficiente está encerrada nesse escopo. O ciclo v3
permanece fechado e inconclusivo. `3478`, BEHOLDER/BONELORD e as matrizes de
Hellgate não receberam evidência nova nesta rodada. O próximo avanço de
tradução precisa de uma regra completa ou de material primário que vincule
números e significado; escolher outra coincidência desta varredura não supre
essa lacuna.

A [reprodução pública](../results/round43_clean_replay.json) passou nos quatro
comandos previstos: encerramento v3, publicação R42, repetição integral R43
e **370 testes automatizados**. Os 1.186 arquivos da cópia permaneceram
intactos. Todas as amostras e os resultados corrigidos foram reproduzidos;
a execução usa o mesmo ambiente, sem rede, capturas privadas ou revisão externa.
O manifesto posterior vincula este relatório final e os logs.

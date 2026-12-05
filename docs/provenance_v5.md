# Plano v5, etapa 3 — contexto e autoria, com busca limitada

5 de dezembro de 2026. Base publicada após auditoria: `8011aa5`.
**Nenhum novo par número–inglês nem processo autoral autenticado.** A entrega
é a classificação das relações documentadas, uma concordância executável e
perguntas de autoria específicas, sem transformar contexto em tradução.

## O que foi examinado

| Alvo | Relação sustentada pela fonte | O que continua faltando |
| --- | --- | --- |
| Chayenne 2009 | Uma pergunta sobre a língua recebe os dois fragmentos conhecidos. Eles aparecem nos livros. | A resposta não explica se houve cópia, codificação ou improvisação; nenhum gloss. |
| Avar Tar | O transcript indexado associa a entrada inglesa `bonelord language` ao poema; mantém `4378`. | O comentário inglês é sobre o poema, não sua tradução. Não há evidência nova de progressão de quest por número. |
| Wrinkled Bonelord | `469` é palavra-chave numérica sobre a língua; `0` recebe repreensão no transcript comunitário preservado. `1` referencia Tibia e `486486` é o nome declarado. | São relações de diálogo/identificadores, já conhecidas, não um mecanismo de tradução de livros. |
| Knightmare NPC | Mantida a transcrição canônica anterior de 24 dígitos. | A página atual de NPC não foi recuperada integralmente; nenhum novo contexto/trigger foi autenticado. |
| Knightmare, entrevista 2014 | O anúncio contemporâneo e a tradução portuguesa continuam disponíveis. | O inglês original não foi recuperado; recusa em explicar não confirma texto nem ausência dele. |

Fontes: [entrevista de Chayenne](https://forum.portaltibia.com.br/topic/11420-entrevista-com-chayenne/),
[Avar Tar](https://www.tibiawiki.com.br/wiki/Avar_Tar),
[Wrinkled Bonelord](https://www.tibiawiki.com.br/wiki/A_Wrinkled_Bonelord),
[aviso de 2014](https://forum.portaltibia.com.br/topic/29686-tibiaevents-entrevista-knightmare/),
[tradução da entrevista](https://portaltibia.com.br/pt/tibiaevents-entrevista-com-knightmare/).
Detalhes de acesso e julgamentos estão nas [fichas](../data/provenance_v5/source_cards.json).

A releitura de Chayenne usou a mesma captura da R31, com hash conferido. A
pergunta e os dois grupos foram localizados na seção inglesa em ordem correta;
a versão portuguesa e citações posteriores na página não são observações novas.
Não concluímos que Chayenne copiou deliberadamente: a igualdade numérica é
verificável, mas o processo que ela usou continua desconhecido.

Na consulta de NPCs, houve correção explícita de rotas: o nome é
A_Wrinkled_Bonelord, e Knightmare tem uma página de pessoa e outra de NPC.
As três leituras HTTP diretas de NPC retornaram 403; não contornamos a restrição.
O conteúdo disponível no índice e nas capturas anteriores é identificado como
parcial/comunitário. Isso impede concluir que um NPC nunca responda a outros
números ou que nenhuma quest dependa deles. Não fizemos testes dentro do jogo.

## Tentativa delimitada de recuperar o original de 2014

O link externo do aviso de 16/10/2014 leva somente à homepage TibiaEvents.
Duas consultas específicas não trouxeram o artigo inglês. O índice CDX de 2014
retornou quatro capturas mensais dessa homepage. A primeira posterior ao anúncio,
22/12/2014, foi recuperada com HTTP 200 e hash registrado. Não contém menção a
Knightmare ou link de entrevista no HTML examinado. Não inferimos que a entrevista
não existiu: o endereço do artigo permanece desconhecido. A trilha encerra aqui,
sem enumerar arbitrariamente todo o arquivo do site.

Foram quatro consultas de busca, oito aberturas e dois cliques pelo leitor;
falhas contam como operações. Houve ainda cinco GETs diretos: três 403 de NPC,
um 200 do CDX e um 200 da captura histórica. São leituras, não cinco fontes
independentes. O arquivo foi consultado pela homepage identificada, porque o
link contemporâneo não fornece endereço específico de artigo.
[Log de descoberta](../data/provenance_v5/discovery_log.json),
[HTTP](../data/provenance_v5/http.json), [escopo](../data/provenance_v5/scope.json).
Hashes de retornos da ferramenta não são hashes das páginas; o catálogo distingue isso.

## Concordância utilizável, sem inventar localizações

```sh
python3 scripts/concordance_469.py 3478 --context 12
python3 scripts/concordance_469.py 4378
```

A consulta recebe somente dígitos e busca ocorrências sobrepostas dentro de
cada livro ou grupo numérico transcrito, sem atravessar fronteiras. Retorna
ID, tipo de fonte, grupo, posição e contexto. Não substitui `4378` por `3478`,
não atribui palavras e não considera as cópias evidência independente.
Conferências conhecidas: 3478 em 24 livros; 4378 em nenhum dos 70; Chayenne em 11 e 9 livros.
[Exemplo 3478](../results/provenance_v5_concordance_3478.json).

O índice de Avar atribui a ele Stonehome e coordenadas 33249,31768,7. Esse dado
é guardado como localização atribuída ao NPC, não aos livros. Localizações
sem fonte suficiente continuam nulas. Não convertimos offsets de texto em mapa.
Nenhuma correlação entre motivos e regiões foi calculada com posições inventadas.

## Conferência e reprodução

As contagens conhecidas, preservação de 4378/localizações e rejeição de entradas
inválidas foram conferidas. A consulta 3478 reproduziu exatamente a saída em
uma cópia mínima dos quatro arquivos públicos necessários, sem capturas privadas
ou rede. [Conferências](../results/provenance_v5_checks.json) e
[verificação de fontes](../results/provenance_v5_verification.json) registram
o resultado. Hashes dos cinco corpos HTTP e dos quatro retornos de ferramenta
foram rechecados localmente; isso não é validação semântica independente.

Os 422 testes citados pertencem à auditoria anterior, cujo código científico
permaneceu inalterado. Esta etapa acrescenta uma utilidade de consulta e
documentação, sem alegar uma nova rodada de cifra ou novos testes científicos.
O [manifesto](../data/provenance_v5/publication_manifest.json) fixa os artefatos
desta entrega; README e memórias continuam como documentos de estado.

## Decisão e material preparado

A busca acrescenta organização e limites, mas nenhuma restrição semântica
nova capaz de selecionar uma leitura entre alternativas. Portanto, a etapa 4
não é acionada por esses dados: não há outra cifra ou classificador de origem
para iniciar automaticamente. Os originais XLSX recém-conferidos esclarecem a
representação comunitária, não a autoria original de Tibia.

As [perguntas de autoria](authorship_questions_v5.md) estão prontas, com fonte,
sequência e escopo separados. **Nenhum contato foi enviado.** Uma resposta precisa
distinguir cada mensagem/versão e permitir verificação; comentário genérico sobre
mistérios, silêncio ou recusa não decidem a missão.

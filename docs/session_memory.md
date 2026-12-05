# Memória de continuidade da sessão

Atualizada em 2026-12-05 ao concluir o ciclo delimitado do plano v5.
Ler [missão](mission_memory.md), [plano](mission_plan_v5.md) e
[decisão por alvo](cycle_v5_decision.md). **A missão de tradução não foi resolvida.**

## Estado atual e próxima decisão

Nenhuma tradução validada, nenhuma produção sem texto demonstrada. Etapas 1–3
entregues, etapa 4 não acionada, etapa 5 conclui o ciclo como inconclusivo.
Não abrir automaticamente R50, nova variante de prefixos ou busca documental
ilimitada. Retomar quando houver restrição externa nova, previsão estrutural
executável e ainda não testada ou capacidade nova demonstrada em controles.
Hipóteses próprias continuam autorizadas; glosa oficial não é requisito absoluto.

[Perguntas específicas de autoria](authorship_questions_v5.md) estão preparadas;
nenhum contato foi enviado. Envio requer instrução expressa. Não confundir a
conclusão operacional deste ciclo com prova de que 469 não tem significado.

## Última entrega: proveniência e concordância

- Base publicada: `8011aa5` (auditoria de informação). Consultar Git para HEAD atual.
- [Relatório](provenance_v5.md), `data/provenance_v5/progress.json` e fichas/logs.
- Três lacunas delimitadas: entrevista inglesa de 2014; entradas/respostas de
  NPCs; contexto de autoria da resposta de Chayenne em 2009. Quatro consultas,
  oito aberturas, dois cliques e cinco GETs diretos; não são fontes independentes.
- Releitura da captura R31 de Chayenne com hash conferido: pergunta sobre a
  língua seguida dos dois fragmentos. Nenhum gloss ou método de produção.
- Três páginas atuais de NPC retornaram 403; material indexado/anterior foi
  rotulado como parcial/comunitário. Nenhum teste dentro do jogo foi realizado.
- O aviso de 2014 fornece somente a homepage TibiaEvents. CDX trouxe quatro
  capturas mensais de 2014; a de 22/12 foi recuperada, sem menção/link da entrevista
  no HTML examinado. Original inglês não recuperado; não concluir inexistência.
- Concordância: `python3 scripts/concordance_469.py 3478 --context 12`.
  Ocorrências dentro de livros/grupos, sem atravessar fronteiras. 3478 em 24
  livros; 4378 em nenhum livro, preservado em Avar; Chayenne em 11/9 livros.
  Avar/Stonehome é atribuição do índice; localizações dos livros permanecem nulas.
- Conferências da utilidade em `results/provenance_v5_checks.json`; a etapa não
  introduz modelo de cifra nem aumenta a contagem da suíte científica.

## Auditoria de informação entregue

[Relatório congelado](information_audit_v5.md); `data/information_v5/progress.json`.

- Quatro XLSX originais recuperados no commit kimlage fixado, SHA/tamanho
  conferidos. Todas as 70 linhas Books concordam nos cinco campos examinados;
  três abas DigitCodeMap_Auto concordam nos 99 códigos/rótulos/contagens.
  A quarta planilha não contém essa aba. Outro leitor XML conferiu 3.148 células.
- Originais ignorados em `data/private/information_v5/workbooks`; fontes e
  extrações pertinentes públicas. Consistência da mesma linhagem comunitária
  não autentica segmentação nem semântica.
- Cobertura por outro livro nos dígitos brutos, k8/12/16/24:
  98,0%/95,9%/93,9%/91,1%. Contextos internos diferentes dos dois lados:
  40/23/5/4 strings sobrepostas, não amostras independentes.
- Máscara histórica 56/14, k12: 85 dígitos não cobertos, dos quais 58 em três
  trechos com pelo menos 12 dígitos. Não é toda a informação distinta do corpus.
- Mapa manual das principais dependências R1–49; R44–49 usam números brutos.
  Medidas descritivas e desenho prospectivo publicados; nenhum classificador
  novo de origem foi implementado/aplicado.
- 422 testes passaram. Reprodução mínima pública offline passou. Conferências
  independentes de 280 coberturas, 136 máscaras e 3.148 células, na mesma
  infraestrutura; isso não constitui revisão externa.

Reprodução: `make information-audit`. Para conferir XLSX originais, executar
`python3 scripts/information_v5_workbooks.py --fetch` e
`python3 scripts/check_information_v5.py --workbooks`; o primeiro pode usar rede.
Preservar os manifestos e relatórios congelados.

## R49 e decisões anteriores preservadas

[R49](round49.md): espaço final opcional e ajuste conjunto Chayenne/Knightmare,
45 pares de prefixos × 28 papéis de espaço. Mesmos limites e léxico CMU fixado.
7/10 recuperações exatas conjuntas em cada desenho positivo, mas só 1/10 e 0/10
soluções únicas completas. Os ajustes reais individuais continuam ambíguos.
Todas as 1.260 estruturas conjuntas excluídas dentro da família/léxico; negativos
conferidos. Avar não foi testado nessa extensão. 416 testes então passaram.
O relatório preserva limites de busca, nulos e custos; não repetir como novidade.

Críticas incorporadas: interromper variações de retorno decrescente; não confundir
58 dígitos de uma máscara com a informação total; distinguir det −18 de
singularidade sobre reais; manter 4378 literal e 3478 como nome contextual,
sem equivalência inglesa/chave presumida. [Avaliação](external_review_assessment.md).

## Técnica e publicação

Checkout `/workspace/tibia-469-research`, remoto público
`https://github.com/felipekelemen/469-tibia-investigation.git`, branch main.
`make round49` audita; `make round49-full` repete buscas;
`python3 scripts/check_round49_publication.py` confere a publicação histórica.

Capturas HTML e retornos completos de ferramentas estão em `data/private/`,
ignorados. Publicar apenas metadados/excertos pertinentes e artefatos de análise.
README curto; histórico preservado em README_history_through_R48.md e relatórios.

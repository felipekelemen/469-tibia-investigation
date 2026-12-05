# Estado do conhecimento — leitura em cinco minutos

**Ao encerrar o ciclo v5: nenhuma tradução de alta confiança e nenhuma origem sem texto
demonstrada.** O objetivo é traduzir uma passagem prioritária; não precisamos
de tradutor universal. [Plano atual](mission_plan_v5.md).

| Questão | O que sabemos | O que não sabemos |
| --- | --- | --- |
| Corpus | 70 livros, 11.263 dígitos; transcrições/hashes reproduzidos, forte reutilização. | Quantas mensagens autorais independentes existem e como foram produzidas. |
| 5.729 códigos | Roundtrip consistente com mapa/segmentação importados e 195 zeros iniciais omitidos. | Origem, unicidade e significado. Quatro XLSX originais agora conferidos sem divergências; isso não autentica a tabela. |
| Validação entre livros | Todos se conectam por trechos de 12 dígitos. Máscara histórica deixa 58 dígitos em três trechos de um reservado específico. | Isso não mede toda a informação do corpus; cópias não são amostras novas. |
| Chayenne | Partes de 36 e 13 dígitos ocorrem 11 e nove vezes nos livros. | Significado; nenhum plaintext paralelo autenticado. |
| Knightmare | 24 dígitos, sete grupos; muitas leituras e fraca recuperação nos modelos recentes. | Uma frase correta identificável; melhor escore não a escolhe confiavelmente. |
| Avar Tar | Poema preservado com 4378; modelos finitos excluídos. | Tradução; a frase inglesa que comenta o poema não é gloss. |
| 3478 | Uso contextual como nome de criatura documentado. | Equivalência literal BEHOLDER/BONELORD, ID interno ou chave. |
| Hellgate | Construções 3×3/4×4/5×5 testadas; matriz posterior det −18, não invertível mod 26/10 e invertível mod 29. | Sincronia da mudança com rename e função criptográfica; faltam contagens/versionamento completos. |
| Origem sem texto | Modelos numéricos/cópia também descrevem inglês cifrado conhecido; classificador R29 falhou em controles. | Se algum autor gerou determinada sequência sem mensagem-base. |
| Quest | Contexto inglês e ocorrências numéricas podem orientar concordância. | Não demonstramos progresso de quest que exija decifrar 469; isso não prova que inexista. |

## Alegações examinadas e limites

- [R40](round40.md): operações publicadas da inversa de Hellgate não reproduzem
  a tradução alegada.
- [R42](round42.md): dois pares alegados incompatíveis com código fixo não vazio
  por letra. Não exclui todo mecanismo possível.
- [R43](round43.md): fator 13 em Avar não forneceu tradução validada.
- [R48](round48.md): Avar excluído na tabela de prefixos/espaços estritos e
  léxico fixado. Knightmare/Chayenne com muitas leituras sem confiança.
- [R49](round49.md): mesmo com espaço final opcional, uma tabela compartilhada
  Knightmare/Chayenne é incompatível nessa família/léxico. Não prova que as
  duas fontes necessariamente usem sistemas diferentes.

**Decisão:** suspender variantes dessa linha e [encerrar o ciclo v5 como
inconclusivo](cycle_v5_decision.md). A [auditoria de informação](information_audit_v5.md)
fechou a lacuna XLSX e reproduziu dependências/cópias. A [pesquisa dirigida de
proveniência](provenance_v5.md) confirmou contextos já conhecidos, sem novo par
semântico ou procedimento de produção. O original inglês da entrevista de 2014
não foi recuperado; três transcrições atuais retornaram HTTP 403 e só foram
avaliadas por material anterior ou indexado, com esse limite declarado.

Outro ataque exige restrição nova, previsão estrutural discriminante ainda não
testada ou ganho de capacidade demonstrado em controles. Não exigimos glosa
oficial como única entrada. Uma concordância literal está disponível em
`scripts/concordance_469.py`; [perguntas de autoria](authorship_questions_v5.md)
estão preparadas, mas não foram enviadas. A missão de tradução permanece aberta;
o encerramento deste ciclo não demonstra inexistência de sentido.

Documentação: [corpus](corpus.md), [R1–30](rounds_01_30_review.md),
[conclusão histórica v3](mission_conclusion_v3.md),
[hipóteses/negativos](hypotheses.json), [críticas](external_review_assessment.md).

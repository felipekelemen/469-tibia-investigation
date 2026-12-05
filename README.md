# 469-tibia-investigation

**Ciclo v5 encerrado como inconclusivo: nenhuma tradução validada e nenhuma origem sem texto demonstrada.**
Objetivo: obter uma tradução local de alta confiança de Avar Tar, Knightmare,
Chayenne ou passagem importante dos livros, com regra reproduzível e evidência
que distinga leituras concorrentes. Não exigimos tradutor universal.

| Para entender o projeto | Documento |
| --- | --- |
| O que sabemos e o que continua aberto | [Estado do conhecimento](docs/knowledge_state.md) |
| Próximas etapas, critérios de entrada e parada | [Plano v5](docs/mission_plan_v5.md) |
| Críticas externas: concordâncias e correções | [Avaliação](docs/external_review_assessment.md) |
| Último experimento e decisão | [Rodada 49](docs/round49.md) |
| Auditoria posterior: originais XLSX e informação disponível | [Etapa 2 do plano v5](docs/information_audit_v5.md) |
| Contexto das falas e limites da pesquisa de autoria | [Proveniência](docs/provenance_v5.md) |
| Conclusão deste ciclo e condições de reabertura | [Decisão v5](docs/cycle_v5_decision.md) |
| Continuidade | [Missão](docs/mission_memory.md) · [Sessão](docs/session_memory.md) |

A linha recente de tabelas com prefixos está suspensa como prioridade. Mesmo
com espaço final opcional, a R49 exclui uma tabela compartilhada para Chayenne/
Knightmare dentro do modelo e vocabulário testados. Os ajustes individuais
continuam ambíguos. Isso não demonstra que os textos sejam intraduzíveis.

A auditoria verificou quatro XLSX originais sem divergências nos campos examinados
e mediu a reutilização nos dígitos brutos. A pesquisa dirigida de contexto/autoria
não trouxe equivalência ou procedimento novo. A missão continua sem solução;
outro ataque exige restrição nova, previsão estrutural discriminante ainda não
testada ou ganho de capacidade demonstrado em controles. Não há R50 automática.

## Dados e limites

- 70 livros e 11.263 dígitos, com muita reutilização; não são 70 réplicas.
- A camada de 5.729 códigos é reproduzida **condicionalmente** a mapa/segmentação
  importados. Não é tradução nem tokenização autenticada. [Auditoria](docs/corpus.md).
- 3478 é nome contextual documentado; não é equivalência BEHOLDER/BONELORD provada.
- Matrizes 3×3/4×4/5×5 foram testadas; cronologia da mudança e papel criptográfico
  continuam sem confirmação. Falhas excluem somente famílias declaradas.
- Código/testes e reprodução interna não substituem evidência semântica.

## Reproduzir

Python 3.11+, NumPy (versão em requirements.txt); testes históricos também usam
g++ com C++17. A reprodução recente usa referências já versionadas, sem rede.

```sh
python -m pip install -r requirements.txt
make test
make round49
make round49-full
make information-audit
python3 scripts/check_round49_publication.py
python3 scripts/concordance_469.py 3478 --context 12
```

A concordância busca números dentro de livros e grupos transcritos, preservando
`4378` em Avar e identificando localizações desconhecidas. Não atribui traduções.
[Perguntas específicas de autoria](docs/authorship_questions_v5.md) foram
preparadas; nenhum contato foi enviado.

Protocolos, sementes, limites e hashes estão em data/; scripts em scripts/;
saídas e logs em results/. Fontes de corpus: [manifesto](sources/manifest.json)
e [originais preservados](data/round30_reference/SOURCES.json).

Histórico: [R1–30](docs/rounds_01_30_review.md),
[conclusão histórica v3](docs/mission_conclusion_v3.md),
[registro de hipóteses](docs/hypotheses.json) e
[README integral anterior](README_history_through_R48.md).
Os relatórios/protocolos históricos são preservados; o plano v5 rege a continuidade.

Código original MIT. Texto de Tibia ©CipSoft GmbH; fontes upstream preservam
seus termos. Projeto independente. [Atribuições](docs/attribution.md).

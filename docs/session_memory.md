# Memória de continuidade da sessão

Atualizada em 2026-12-05 após a etapa 2 do plano v5.

## Última entrega: auditoria de informação, sem nova cifra

- Base da entrega: d49426838fa08527fab88c5f15785a66c7ee85e8. Consultar Git para a publicação atual.
- Relatório: [information_audit_v5.md](information_audit_v5.md); progresso em data/information_v5/progress.json.
- Quatro XLSX originais recuperados do commit kimlage fixado. SHA/tamanho conferidos;
  todas as70linhas Books concordam em dígitos, símbolos, comprimentos e omissões.
  Três tabelas DigitCodeMap_Auto concordam nos99códigos/rótulos/contagens; a
  quarta não tem essa aba. 3.148 células verificadas por outro leitor XML.
- Objetos originais em data/private/information_v5/workbooks (ignorados), extrações
  pertinentes e fontes públicas em data/information_v5. Não confundir consistência
  entre derivados da mesma pesquisa com autenticação da segmentação ou do inglês.
- Reutilização raw k8/12/16/24: 98,0%/95,9%/93,9%/91,1% das posições cobertas por
  correspondência em outro livro. Componentes70;70;68+2;67+2+1. Contextos internos
  diferentes dos dois lados:40/23/5/4 strings sobrepostas, não amostras independentes.
- Máscara56/14,k12:85dígitos não cobertos;58em três trechos≥12. Não é a informação
  total do corpus. Contagens históricas e Chayenne11/9 reproduzidas.
- Mapa manual das principais dependências cobre R1–49. R44–49 não usam a camada
  importada. Inventário estatístico e desenho prospectivo publicados; **nenhum
  classificador novo de origem foi executado**. Entropia/distâncias são descritivas.
- 422testes passaram. Reprodução mínima pública sem XLSX/cache/rede passou;
  verificações independentes de280coberturas,136máscaras e3.148células. Mesma máquina.

## Próxima ação: etapa 3, proveniência dirigida

Reutilizar data/round24_sources.json, catálogos R31/R34/R37/R39/R43 e capturas
existentes. Para cada alvo, registrar transcrição, fonte/versionamento, inglês
circundante e o que falta sobre autoria. Não repetir busca genérica ou entrevista
já auditada como descoberta nova. Até três caminhos de fonte/arquivo por lacuna.

Concordância numérica inicial está em results/information_v5_audit.json,
priority_occurrences e reuse.branching_examples. Enriquecer só com localizações
atestadas; book_positions.json são offsets de texto. Não presumir coordenação
entre Chayenne, Knightmare, Avar ou autores dos livros. Não enviar contatos;
pode preparar pergunta específica com documentação para revisão do usuário.

A etapa 2 está concluída como auditoria. O desenho estatístico é condicional,
não obrigação de abrir outra bateria: implementar só se houver comparação
acionável que possa passar nos controles. Não classificar o jogo por ausência
de sinal. Linhas de prefixos/espaços continuam suspensas. Sem restrição/capacidade
nova após etapa 3, adjudicar e encerrar o ciclo inconclusivo segundo plano v5.

## Reprodução desta entrega

make information-audit
python3 scripts/information_v5_workbooks.py --fetch
python3 scripts/check_information_v5.py --workbooks

O segundo comando só é necessário para conferir os bytes dos XLSX; usa rede se
cache ausente. O primeiro é offline e compara as extrações públicas. Dados e
scripts científicos desta auditoria estão congelados por manifesto; preservar.

## Estado anterior preservado — R49

Atualizada em 2026-12-04 após R49 e avaliação das críticas externas.
Ler [missão](mission_memory.md), [plano v5](mission_plan_v5.md) e
[avaliação das críticas](external_review_assessment.md). A revisão preserva
tradução local confiável como objetivo; quests são entrega secundária.

## Último estado

- [R49](round49.md) encerra a prioridade da linha de prefixos/espaços.
  Base publicada anterior: `5e9644aac011578ec4e2bf66702c8a995f089dc5`.
  Consultar Git para commit atual; não presumir que a base seja HEAD.
- Nenhuma tradução validada ou origem sem texto demonstrada.
- Protocolo/64 insumos congelados antes dos ajustes; nenhuma alteração científica
  após congelamento. 416 testes passaram. Reprodução completa em cópia de arquivos públicos e testes
  registrados em results/round49_clean_replay.json. Mesma infraestrutura, não
  revisão externa. Verificar o log ao retomar, não repetir como experimento novo.
- Hipóteses até H169; [progresso](../data/plan_progress_round49.json).

## R49: resultado e limites

Extensão final R48: zero ou um espaço codificado ao fim de cada fragmento;
sem espaço inicial, repetido ou prefixo pendente. Preservar wire_text_frames e
recodificação literal. 26 letras, espaço, célula não usada, 45 prefixos × 28
papéis de espaço; léxico CMU 122.368 formas. Mesmos limites 100.000 nós/1.000
soluções por ajuste. Todos os dígitos/zeros preservados; sem camada importada.

Três modos: Chayenne (duas partes), Knightmare (sete grupos concatenados),
ajuste conjunto com chave única. 20 pares conhecidos de janelas naturais não
sobrepostas com R46–48; 57 pares nulos (19 por família), incluindo preservação
do último dígito de cada fragmento. Não contar os três modos como réplicas.

Recuperação exata dos pares em tabelas uniformes/frequentes: conjunta 7/10 e
7/10; ambos individuais 1/10 e 0/10. Conjunto único completo 1/10 e 0/10;
seis ajustes conjuntos limitados em cada desenho. Melhora pareada nos positivos
não qualifica tradutor geral nem garante identificação de texto real.

Alvos individuais: Chayenne 1.323 textos, um ajuste limitado; Knightmare 11.339,
dez limitados. Mesmos vencedores incoerentes R48. Conjunto: todas 1.260 estruturas
excluídas; 134 registros estruturais agrupados e 362 buscas lexicais com domínio
vazio, confirmados independentemente. O léxico/fronteiras fazem parte da prova.
Avar não foi atacado na R49; seu negativo R48 não é estendido à nova fronteira.

Nulos: Knightmare 19/19 com testemunhas em cada família, todos limitados;
16/19, 12/19 e 17/19 igualam/superam o escore real. Chayenne 3/19, 2/19, 2/19
com testemunhas, nenhum supera/iguala escore real; dois casos limitados.
Conjuntos 0/19 em cada família, completos. Melhor escore não prova semântica.
80.414 chamadas lexicais por execução. Não confundir replay com novas amostras.

## Críticas: decisões incorporadas

- Retorno decrescente das variantes recentes: crítica válida; interromper.
- 58 dígitos: reservado específico mascarado, não informação total dos livros.
- R44–49 não dependem do mapa importado; auditar dependências separadamente.
- Estatística/cópia já estudadas, em particular R29 falhou nos controles.
  Ausência de sinal não prova ausência de texto.
- det −18 não é singularidade sobre reais; falta inversão mod 26/10.
- Plano v4 foi solicitado após R43, não antes de R36. A mudança autorizou
  hipóteses próprias sem glosa oficial; essa autorização permanece.
- 3478: nome contextual, não grafia inglesa/ID/chave comprovados; 4378 de Avar literal.

## Próxima ação autorizada e regra de parada

Executar **etapa 2 do plano v5**, uma auditoria delimitada:
1. Mapa de quais resultados dependem de cada representação; verificar a lacuna
   XLSX/LFS nos commits/fontes existentes, sem fingir que roundtrip autentica semântica.
2. Consolidar reutilização nos dígitos brutos em limiares 8/12/16/24 e contextos
   diferentes; não inferir independência de simples divisão aleatória.
3. Comparar inventário de testes existentes às lacunas estatísticas; preparar
   qualificação por processos conhecidos antes de classificar o real.

Depois, proveniência/contexto dirigido e concordância com localizações atestadas.
book_positions.json são offsets textuais, não coordenadas. Não enviar contatos
sem instrução expressa; pode preparar pergunta de autoria e pesquisar publicação.

**Não abrir automaticamente R50 nem outra variante de prefixos/espaços.**
Novo ataque exige restrição nova, previsão discriminante ou ganho de capacidade
medido. Uma abordagem e no máximo uma extensão motivada por ciclo; sem condição
concreta, encerrar inconclusivo. Não restaurar exigência absoluta de glosa oficial.

## Técnica

Checkout `/workspace/tibia-469-research`; remoto público
`https://github.com/felipekelemen/469-tibia-investigation.git`.
`make round49` audita; `make round49-full` repete buscas;
`python3 scripts/check_round49_publication.py` confere publicação/reprodução.
README simplificado; histórico anterior preservado em README_history_through_R48.md.

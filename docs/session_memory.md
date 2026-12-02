# Memória de continuidade da sessão

Atualizada em 2026-12-02 após a rodada 46. O usuário confirmou que devemos
continuar com este foco, registrá-lo na missão e na sessão, e pediu novamente
para continuar durante a rodada. Seguir a [memória da missão](mission_memory.md)
e o [plano v4](mission_plan_v4.md).

## Objetivo ativo

Descobrir traduções locais de alta confiança com hipóteses próprias e ataques
executados. Não exigir glosa oficial prévia nem tradutor universal. O objetivo
desta conversa permanece ativo; isso não significa memória global de outras
conversas nem uma tradução já encontrada. Negativos têm alcance delimitado.

## Último estado experimental verificado

- Rodada concluída: **46**; [relatório](round46.md) e
  [estado computável](../data/plan_progress_round46.json).
- Base da rodada: `b0cae1478efd61996cbb90a054a0c4ff00b1c4f8`. Esta memória
  integra a publicação seguinte; consultar o Git para o commit atual.
- Hipóteses registradas até **H159** em [hypotheses.json](hypotheses.json).
- Reprodução completa em cópia pública e **391 testes passaram**.
- Nenhuma tradução validada ou prova universal de ausência de tradução.

A R44 exigia uma palavra por grupo em base26 e excluiu Avar apenas dentro
desse modelo e léxico. A R45 permitia palavras internas, mas conservava
fronteiras de palavras entre os números. A R46 permite palavras atravessarem
essas fronteiras. Cada inteiro continua convertido separadamente; não
concatenar dígitos antes da conversão nem inverter a mensagem globalmente.

Modelos, léxico, orçamento e sementes da R45 foram conservados. Chaves antigas
foram reavaliadas sob a fronteira livre, tanto nos alvos quanto em seus
controles. As duas partes de Chayenne continuam separadas: o resultado é
idêntico ao da R45, explicitamente reutilizado, não um ataque novo.

A avaliação usa 40 janelas naturais novas: 20 longas de 88 letras e 20 curtas
de 19 letras, cortadas em blocos com as extensões canônicas dos alvos. Há
cortes dentro de palavras. O perfil Knightmare preserva o sexto grupo como
zero literal. As 120 codificações reutilizam essas janelas, sem independência
entre variantes. Comprimentos decimais e todas as repetições reais não são
forçados; no Avar bijetivo real há 86 letras, contra 88 nos controles.

Por configuração longa: 17/20 sequências de letras exatas, 13/20 com todas
as palavras corretas e 99,72% por caractere. As duas buscas concordam em todos
os 20 casos, incluindo três leituras erradas. Exemplos: SURE/UP viram PURE/US,
e DIXON vira LID ON. Convergência não garante autenticidade. Nos dois perfis
canônicos curtos: 0/20 letras inteiramente corretas; chaves erradas superam
a verdadeira em 16/20 e 17/20. O pontuador curto continua insuficiente.

Avar permanece incoerente e deixa oito letras fora da segmentação lexical.
Knightmare seleciona `SHE RANDLE TIME THE YOU`; outra configuração produz
`EAST HE MORE LINE AND BY`. São saídas do otimizador, não traduções ou
instruções da lore. Todas as configurações válidas discordam entre buscas.
Transferências de chaves, com símbolos não vistos mascarados, não confirmam
texto. Nenhuma família completa foi excluída pela busca heurística.

Reutilizamos 76 controles da R45, não novas amostras. Pontuações finais pelo
menos iguais às reais: Avar 7/19 embaralhados e 6/19 uniformes; Knightmare 3/19
e 5/19. Ganhos pelo menos iguais aos reais: 5/19, 7/19, 12/19 e 16/19.
Retirar fronteiras também aumenta pontuações mecanicamente. Não tratar essas
caudas como probabilidade de tradução correta ou confirmação semântica.

## Próxima hipótese autorizada, ainda não executada

Reduzir a prioridade da rota de inteiros em base26, após as R44–46. Investigar
um mecanismo distinto sobre os dígitos brutos: **códigos de um ou dois dígitos
por letra, com dígitos de prefixo determinando a extensão**, no estilo
straddling checkerboard. Uma tabela compartilhada deve explicar toda a entrada,
sem impor uma frase inglesa desejada.

Antes de executar:

1. Confirmar a diferença em relação às famílias já examinadas. R20/21 usam
   ordinais/ASCII e permutações/chaves decimais; R23 trata imagens de dígitos em
   unidades; R42 verifica frases fornecidas. A revisão local não identificou
   uma busca de inglês desconhecido com essa regra específica de prefixos.
2. Fixar a estrutura da tabela, o tratamento de células extras, zero,
   fronteiras e estados iniciais. Não apagar dígitos para obter encaixes.
3. Qualificar o método em positivos comparáveis antes de interpretar saídas
   reais; preservar limitações nos trechos curtos e no pontuador de linguagem.
4. Executar os ataques prioritários e controles equivalentes, contabilizando
   reutilização de trechos dos livros e de Chayenne. Publicar leituras literais
   promissoras com chaves e limites, sem promover palavras isoladas a tradução.

Não repetir a R46 como novidade nem voltar exclusivamente à aquisição de
fontes. O fechamento histórico do plano v3 não bloqueia hipóteses próprias.
Não assumir 3478, BEHOLDER/BONELORD ou Hellgate como traduções conhecidas;
preservar o `4378` literal de Avar.

## Retomada técnica

Checkout: `/workspace/tibia-469-research`; remoto:
`https://github.com/felipekelemen/469-tibia-investigation.git`.
Ler [AGENTS.md](../AGENTS.md) e conferir o Git antes de editar. Preservar
protocolos e manifestos congelados; novas rodadas usam novos artefatos.
Reprodução: `make round46` ou `make round46-full`.
Verificação: `python3 scripts/check_round46_publication.py`.
Atualizar esta memória após a próxima rodada.

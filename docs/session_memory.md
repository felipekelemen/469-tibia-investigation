# Memória de continuidade da sessão

Atualizada em 2026-12-02 após a rodada 45. O usuário confirmou em 2026-12-01:
“Continuar com este foco e objetivo. Registre na memória da missão do projeto
e da sessão”, e pediu novamente para continuar durante esta rodada.

## Decisão ativa

Seguir a [memória da missão](mission_memory.md) e o [plano v4](mission_plan_v4.md).
Descobrir leituras locais de alta confiança com hipóteses próprias, sem exigir
glosa oficial prévia nem tradutor universal. O objetivo desta conversa está
ativo pela ferramenta de objetivos da sessão. Isso não representa tradução
encontrada nem memória global de outras conversas.

## Último estado experimental verificado

- Rodada concluída: **45**; relatório [R45](round45.md) e estado
  [plan_progress_round45.json](../data/plan_progress_round45.json).
- Base da rodada: `47c3ef69c1291d14d8c0c537cf24ea09f872fe67`. Consultar o Git
  para o commit de publicação; esta memória integra essa publicação.
- Hipóteses registradas até **H156** em [hypotheses.json](hypotheses.json).
- Nenhuma tradução validada, nem prova universal de ausência de tradução.
- Reprodução completa em cópia pública e **386 testes passaram**.

A R44 tratou cada grupo decimal como uma palavra em base26 com alfabeto
arbitrário. Excluiu Avar somente nessa família e léxico. Knightmare permaneceu
ambíguo. Não ampliar esse negativo para a R45 ou outras famílias.

A R45 permite várias palavras por grupo e usa busca heurística de permutações,
tetragramas e segmentação lexical. Ainda exige que palavras não atravessem
os espaços entre grupos numéricos. As partes de Chayenne são sequências
separadas. Base canônica e bijetiva, ambas nas duas direções; o zero invalida
a bijetiva de Knightmare. Os parâmetros não foram ajustados às saídas reais.

Avaliação: dez janelas naturais por perfil, cada uma sob quatro codecs.
Letras inteiramente corretas em 37/40 ajustes longos, 4/40 no perfil Chayenne
e 1/40 no perfil Knightmare. A segmentação longa foi exata em 29/40. Os totais
reutilizam textos: não são amostras independentes. Em 17 ajustes Chayenne e
24 Knightmare, chaves erradas pontuam acima da verdadeira. Aumentar só a busca
não resolve essa falha do pontuador curto.

Saídas reais não formam mensagens confiáveis. Avar deixa 15 letras fora da
segmentação lexical; Chayenne produz `RU BUT HE COUNTED THROW MANY IS` e
`GS WELL WALK`; Knightmare produz `SHE | DO | NALE | TIME | THE | [R] | UP`.
São saídas do otimizador, não traduções. Todas as configurações válidas têm
discordância entre as duas buscas. Transferências sem refit não confirmam texto.

Nos 114 controles, Chayenne tem 2/19 embaralhamentos e 0/19 uniformes com
pontuação pelo menos igual; caudas corrigidas 0,15 e 0,05, resolução 1/20.
Isso não é evidência semântica, probabilidade de tradução correta nem correção
de toda a seleção histórica. Nenhuma família completa foi excluída na R45.

Dois reparos estão documentados: conversão `int64` para JSON ao gravar contagens
e tolerância `1e-12` na conferência de médias, cujas diferenças foram de até
`3,6e-15`. Código, manifestos e logs iniciais foram preservados. Qualificação
e textos reais permaneceram idênticos byte a byte; controles inicialmente
não salvos foram reproduzidos com as sementes congeladas.

## Próxima ação autorizada

Testar a restrição restante: **espaços entre números podem separar blocos
criptográficos sem separar palavras**. Permitir que palavras atravessem essas
fronteiras em Avar e Knightmare, mantendo uma única permutação por mensagem.
Conservar as duas partes de Chayenne como fontes separadas, sem inventar
continuidade entre elas.

1. Fixar hipótese, parâmetros e controles antes das saídas reais.
2. Priorizar Avar, onde o método mostrou capacidade maior nos positivos.
3. Medir letras e segmentação separadamente; tratar pontuação e ambiguidade
   curta como limitações, sem impor uma frase desejada.
4. Repetir toda a seleção nos controles e publicar candidatas literais e limites.

**A rodada seguinte ainda não foi executada.** Não repetir a R45 como nova
hipótese. Se essa extensão também não identificar texto, reavaliar as famílias
de inteiros antes de gastar mais busca; seguir as alternativas do plano v4 com
um mecanismo novo e capacidade demonstrada. Não retornar exclusivamente à
aquisição de fontes nem restabelecer as condições de reabertura do plano v3.

## Retomada técnica

Checkout: `/workspace/tibia-469-research`. Remoto:
`https://github.com/felipekelemen/469-tibia-investigation.git`.
Ler [AGENTS.md](../AGENTS.md) e conferir o estado do Git antes de editar.
Preservar arquivos e manifestos congelados; novas rodadas usam novos artefatos.

Reprodução: `make round45` ou `make round45-full`.
Verificação da publicação: `python3 scripts/check_round45_publication.py`.
Atualizar esta memória ao concluir a próxima rodada.

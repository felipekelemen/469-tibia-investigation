# Memória de continuidade da sessão

Atualizada em 2026-12-01 a pedido do usuário: “Continuar com este foco e objetivo.
Registre na memória da missão do projeto e da sessão”.

## Decisão ativa

Seguir a [memória da missão](mission_memory.md) e o [plano v4](mission_plan_v4.md).
Descobrir leituras locais de alta confiança com hipóteses próprias, sem exigir
glosa oficial prévia nem tradutor universal. O objetivo desta conversa também
foi registrado como ativo pela ferramenta de objetivos da sessão.
Esse registro não representa uma tradução encontrada nem memória global de
outras conversas.

## Último estado experimental verificado

- Rodada concluída: **44**, publicada no commit `22e9e50b88f81bc360863955bbf0505b6cb0ecfb`.
- Relatório: [R44](round44.md); estado computável:
  [plan_progress_round44.json](../data/plan_progress_round44.json).
- Hipóteses registradas até **H153** em [hypotheses.json](hypotheses.json).
- Nenhuma tradução validada, nem prova universal de ausência de tradução.
- Última reprodução experimental: **380 testes passaram**, com buscas e
  controles repetidos em cópia pública. Este pedido de memória não é uma nova
  rodada nem uma nova execução da suíte.

A R44 tratou cada grupo decimal como uma palavra em base 26, com permutação
arbitrária do alfabeto, nas representações canônica/bijetiva e nas duas direções.
As quatro variantes foram incompatíveis com Avar no modelo e léxico declarados;
uma segunda implementação confirmou os negativos completos. O prefixo dos
primeiros dez grupos também foi incompatível nas quatro variantes.

Knightmare produziu pelo menos mil leituras lexicais em cada orientação
canônica; as bijetivas são inválidas pelo zero isolado. Todos os 198 controles
também admitem alguma leitura. Não há candidata inglesa convincente selecionada.
Nos controles positivos, por configuração: 17/20 textos longos foram a primeira
saída, mas 0/20 curtos. As quatro configurações reutilizam os mesmos textos;
não são amostras independentes. Os limites de enumeração permanecem explícitos.

Não houve chave para transferir a Chayenne ou aos livros. Chayenne não foi
rejeitada sob a suposição de que cada fragmento inteiro seja uma palavra.

## Próxima ação autorizada

Preparar e executar o próximo ataque do plano v4: **inferir fronteiras de
palavras dentro dos grupos numéricos, mantendo um alfabeto compartilhado**.

1. Especificar a nova família, suas diferenças em relação à R28/R44 e os limites.
2. Medir recuperação em positivos comparáveis, sem fornecer a frase desejada.
3. Atacar Avar e os fragmentos contínuos de Chayenne; tratar a ambiguidade de
   Knightmare explicitamente. Comparar com controles e leituras alternativas.
4. Publicar saídas literais promissoras com suas chaves e limites; registrar
   resultados negativos sem promover falhas a impossibilidade universal.

**Essa nova rodada ainda não foi executada.** Não repetir a busca da R44 como
se fosse nova hipótese. Não retornar exclusivamente à aquisição de fontes nem
reinstalar as condições de reabertura do plano v3.

## Retomada técnica

Checkout: `/workspace/tibia-469-research`. Remoto:
`https://github.com/felipekelemen/469-tibia-investigation.git`.

Antes de editar, conferir o estado atual do Git e as instruções em
[AGENTS.md](../AGENTS.md). O commit acima é a base experimental; commits
posteriores podem atualizar apenas documentação. Preservar arquivos e
manifestos congelados; escrever novas rodadas em novos artefatos.

Reprodução da R44: `make round44` ou `make round44-full`.
Verificação da publicação: `python3 scripts/check_round44_publication.py`.
Atualizar este arquivo com resultados e próxima ação ao terminar a nova rodada.

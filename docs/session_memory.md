# Memória de continuidade da sessão

Atualizada após a conclusão e reprodução da rodada 48. Seguir a
[memória da missão](mission_memory.md) e o [plano v4](mission_plan_v4.md).
O objetivo permanece descobrir traduções locais de alta confiança por
hipóteses próprias, sem exigir glosa oficial nem tradutor universal.

## Último estado verificado

- Rodada **48**; [relatório](round48.md),
  [progresso](../data/plan_progress_round48.json), hipóteses até **H166**.
- Base: `e4a4aae9c7aa03bb739da8d0ab002bd3f4ef5704`. Consultar Git para a
  publicação atual; esta memória integra a publicação seguinte.
- Reprodução completa em cópia pública confirmou resultados idênticos;
  **408 testes passaram**. Mesmo ambiente, não revisão externa.
- Nenhuma tradução validada nem prova universal de ausência de texto.

## Mecanismo e avaliação

Tabela de prefixos com 26 letras, uma célula de espaço e uma não usada.
Enumeramos 45 pares de prefixos e 28 células de espaço: 1.260 estruturas por
mensagem. Direção normal, início na fronteira de célula e todos os zeros
preservados. Avar/Knightmare concatenam os grupos; Chayenne mantém duas partes
separadas com a mesma tabela. Espaços no começo, no fim ou repetidos são
proibidos. Células de espaço ausentes são agrupadas, sem papel identificado.

Solucionador lexical da R44, mapa injetivo, léxico CMU de 122.368 formas.
Limites: 100.000 nós e 1.000 soluções por ajuste. Bigramas de palavras da R44;
contexto reinicia em cada parte de Chayenne. Sem frase desejada. Cinco melhores
saídas por ajuste e hash de todo conjunto encontrado. Limites nunca são UNSAT.

60 janelas naturais de Silas Marner/North and South, sem sobreposição de
posições com R46/47 ou ocorrência integral nas fontes do modelo. As obras já
foram usadas em outras frentes. Comprimentos decimais iguais aos reais,
incluindo o sexto grupo zero de Knightmare; outras propriedades não são todas
igualadas. Grupos sintéticos podem começar em zero por cortes no fluxo bruto.

Dez tabelas aleatórias e dez com espaço/E/T/A/O/I/N/H em códigos curtos por
perfil. Recuperação exata do texto completo com espaços, respectivamente:

- Avar: 8/10 e 10/10; somente 1/10 única em cada desenho.
- Chayenne: 3/10 e 6/10; nenhuma única.
- Knightmare: 1/10 e 0/10; nenhuma única e todos com algum limite.

Janelas distintas entre desenhos; não é comparação causal pareada. Extensões
com espaços nas tabelas de frequências: 81–89, 34–39 e 16–21 caracteres.

## Resultados reais e controles

**Avar:** 446 rejeições estruturais e 814 negativas lexicais entre as 1.260
escolhas. Agrupamento de espaços ausentes produz 484 buscas lexicais, todas
completas. Parser independente e comparação direta com o dicionário confirmam
um domínio vazio em cada ajuste. Exclusão exata só do modelo/fronteiras/léxico
declarados, não de todo inglês, outras línguas ou mecanismos.

**Chayenne:** cinco estruturas possíveis, todas com célula de espaço `5`:
prefixos `0,1`, `1,2`, `1,3`, `1,8`, `1,9`. Encontrados 1.323 textos distintos,
com um ajuste limitado; é limite inferior. Primeira saída:
`HE I WEB SHE WYBLE US NOBORU / SSN OU UY BE`.
Não é tradução nem confirmação de que 5 signifique espaço no jogo.

**Knightmare:** 30 estruturas com testemunhas, dez limites e 11.339 textos
encontrados. Exemplos: `SHE DAELIM TO ASK`, `SHE GAELIC TO ASK`,
`THIS KIND NOVELTY`. Não inserir palavras, corrigir nomes ou inferir lore.
Transferências sem reajuste não confirmam texto; células não vistas são `?`.

114 controles novos. Leituras lexicais, embaralhados/uniformes: Avar 0/19 e
0/19; Chayenne 2/19 e 3/19; Knightmare 19/19 e 19/19. Pontuação ≥ real:
Chayenne 0/19 e 1/19; Knightmare 13/19 e 4/19. Caudas +1: 0,05/0,10 e
0,70/0,25. Não são probabilidades de tradução correta ou correção histórica.
Um controle uniforme de Chayenne e todos os 38 de Knightmare são incompletos,
mas têm testemunha. Avar não tem escore real para essa comparação.

## Consequência conjunta e próxima hipótese

Incluindo configurações incompletas, os conjuntos possíveis de Chayenne e
Knightmare são disjuntos. Nas cinco estruturas de Chayenne, Knightmare termina
em espaço `5`, proibido pelo protocolo. Uma tabela compartilhada é impossível
sob as regras estritas da R48. É consequência dos mesmos resultados, não
nova evidência estatística independente nem glosa autenticada.

**Próxima hipótese autorizada, ainda não executada:** permitir um espaço
codificado final opcional por fragmento, uniformemente, e testar uma tabela
compartilhada entre Chayenne e Knightmare. Isso testa a fronteira responsável
pela incompatibilidade e acrescenta restrições conjuntas, sem frase desejada.

Antes dos alvos, fixar regras de início, espaços internos e fragmentos; gerar
pares conhecidos com chave compartilhada e comprimentos comparáveis; medir
recuperação e executar controles equivalentes. Comparar ajuste conjunto com
individual. Cópias de livros/Chayenne não são validação semântica independente.
Essa extensão não reclassifica os negativos estritos da R48.

A restrição anterior de 3478 não produzir oito letras continua condicional ao
modelo de célula/letra. Não assumir BEHOLDER/BONELORD como tradução. Preservar
4378 literal de Avar. Nenhuma relação nova com Hellgate foi demonstrada.

O ciclo v3 encerrado é histórico; plano v4 e objetivo local permanecem ativos.
Não repetir esta rodada como novidade nem voltar exclusivamente a buscar fontes.

## Retomada técnica

Checkout: `/workspace/tibia-469-research`; remoto:
`https://github.com/felipekelemen/469-tibia-investigation.git`.
Ler AGENTS.md e conferir Git. Preservar protocolos, resultados e manifestos.
`make round48` audita; `make round48-full` repete tudo;
`python3 scripts/check_round48_publication.py` verifica a publicação.
São 71.087 chamadas do solucionador e 223.020 escolhas estruturais por execução.
Reproduções não são novas amostras. Atualizar esta memória após a próxima rodada.

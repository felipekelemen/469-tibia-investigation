# Memória de continuidade da sessão

Atualizada após a conclusão e reprodução da rodada 47. Seguir a
[memória da missão](mission_memory.md) e o [plano v4](mission_plan_v4.md).
O objetivo continua sendo descobrir traduções locais de alta confiança por
hipóteses próprias, sem exigir glosa oficial prévia ou tradutor universal.

## Último estado experimental

- Rodada científica executada e auditada: **47**; [relatório](round47.md),
  [progresso](../data/plan_progress_round47.json), hipóteses até **H162**.
- Base: `f6bddc0b0b94ff6a416bb3b10918ab41da0f5212`. Consultar Git para a
  publicação atual; esta memória integra o commit seguinte.
- Reprodução completa em cópia pública confirmou resultados idênticos; **398 testes passaram**.
- Nenhuma tradução validada ou prova universal de ausência de tradução.

## O que foi testado

A R47 separa os dígitos brutos com dois prefixos: oito células de um dígito
mais vinte de dois. São 26 letras distintas e duas posições não usadas.
Enumeramos os 45 pares; uma célula nunca é apagada nem produz espaço nesta
rodada. O segundo dígito de uma célula não reinicia a regra de prefixo.
Prefixo pendente ou mais de 26 células observadas invalida a configuração.

Avar e Knightmare concatenam seus grupos antes do parser, conservando cada
zero; as células podem atravessar espaços numéricos. Chayenne mantém duas
partes separadas, com a mesma tabela. Todas começam em fronteira de célula;
direção normal. As letras são descobertas por duas buscas heurísticas por
par, com modelo e orçamento da R45. Nenhuma frase inglesa foi fornecida.

A avaliação usou 30 janelas naturais novas, sem sobreposição de posições com
as da R46. Igualou as extensões decimais dos grupos e o sexto grupo zero de
Knightmare. Recuperação integral de letras: Avar 8/10, Chayenne 1/10,
Knightmare 0/10; palavras e espaços: 6/10, 1/10, 0/10. Prefixos corretos:
10/10, 10/10, 5/10. Fornecê-los não melhora a contagem de recuperações exatas.
Chaves erradas superam a verdadeira em 2/10, 4/10 e 10/10 seleções completas.

Limitação importante: tabelas aleatórias produzem muitos códigos duplos.
Os positivos têm 64–74, 26–31 e 12–16 letras, enquanto as representações reais
válidas têm 88–104, 36–46 e 17–23. Não são réplicas de todas as propriedades
reais, nem fontes nunca examinadas pelo projeto. O modelo de linguagem não
foi treinado nessas obras e nenhuma janela inteira consta de suas fontes.

## Saídas e controles

- Avar seleciona prefixos 0,7; saída incoerente com duas letras fora do léxico.
  As duas buscas concordam nessa saída, sem autenticar significado.
- Chayenne seleciona 1,5: `WIT I THING WITH AND AILS TOO NO ME` e
  `[S] SURE LAY I`. Não corrigir ou completar esses textos.
- Knightmare seleciona 6,7: `AN THE MORE IS AND MANY`. Não é tradução.
- Transferências sem reajuste não confirmam inglês. Células não observadas
  permanecem `?`; a chave de Chayenne deixa prefixo pendente em Knightmare.

São 114 controles novos. Pontuações pelo menos iguais às reais, embaralhados
/ uniformes: Avar 11/19 e 3/19; Chayenne 8/19 e 7/19; Knightmare 10/19 e
9/19. Caudas +1: 0,60/0,20; 0,45/0,40; 0,55/0,50. Não são probabilidades de
tradução correta nem correção de todo o histórico de hipóteses.

3478, como mensagem completa nesse modelo, produz duas, três ou quatro
letras. Assim, não pode representar diretamente BEHOLDER/BONELORD (oito).
É negativo exato dessa relação nesta família, não exclusão de identificadores,
códigos de palavras ou outro algoritmo. Preservar o 4378 literal de Avar.
Nenhuma associação nova com Hellgate foi estabelecida.

## Correção técnica preservada

O processamento inicial completou as buscas, mas falhou ao gravar os controles:
`numpy.int64` no contador não serializava em JSON. A única alteração no ataque
foi converter esse contador em `int`. Código, testes e manifesto originais
estão em `data/round47_reference/`; decisão em `data/round47_correction.json`.
O teste de regressão verifica o caso. Avaliação e alvos ficaram byte a byte
iguais; só os controles não salvos precisaram de repetição técnica.

Por execução completa são 10.526 buscas: 2.170 avaliação, 220 alvos e 8.136
controles. A recuperação técnica e a reprodução não são novas amostras.
O ataque é heurístico e não exclui toda a família de tabelas.

## Próxima hipótese autorizada, não executada

Testar uma célula explicitamente como espaço entre palavras: 26 letras, uma
célula de espaço e uma não usada. Essa regra fornece fronteiras que podem
reduzir a ambiguidade dos textos curtos. Enumerar prefixos e célula de espaço,
descobrindo texto sem glosa. Não apagar zeros arbitrariamente: se zero for
espaço, deve funcionar consistentemente sob a mesma regra.

Antes de executar, fixar espaços iniciais/finais/repetidos e limites entre
fragmentos; qualificar recuperação antes de interpretar alvos. Incluir tabelas
com letras frequentes nas células curtas, para reduzir a diferença de densidade
da R47. Investigar reaproveitar o solucionador lexical exato da R44 nas
fronteiras produzidas; é uma ideia de implementação, ainda não executada.
Manter controles equivalentes, ambiguidades e limites explícitos.

Não repetir R47 como novidade, não tratar suas saídas como traduções, não
restabelecer exigência de glosa oficial ou de tradutor universal. O plano v3
encerrado é histórico; o objetivo e o plano v4 continuam ativos.

## Retomada técnica

Checkout: `/workspace/tibia-469-research`; remoto:
`https://github.com/felipekelemen/469-tibia-investigation.git`.
Ler AGENTS.md e conferir o Git antes de editar. Preservar protocolos e resultados.
Comandos: `make round47`, `make round47-full`,
`python3 scripts/check_round47_publication.py`.
Atualizar esta memória ao concluir a próxima rodada.

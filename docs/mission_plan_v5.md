# Plano v5 — identificar uma leitura, sem uma sequência ilimitada de cifras

Revisado em 4 de dezembro de 2026 após as avaliações externas fornecidas pelo
usuário e o encerramento da R49. Substitui o v4 na execução; preserva os
protocolos históricos. [Avaliação das críticas](external_review_assessment.md).

**Estado em 5/12/2026:** etapas 1–3 entregues; etapa 4 não acionada por ausência
de condição concreta; etapa 5 conclui este ciclo como inconclusivo.
[Decisão e condições de reabertura](cycle_v5_decision.md). O escopo planejado
abaixo fica preservado; a missão de tradução não está resolvida.

## Objetivo em uma frase

**Obter uma tradução local de alta confiança de uma passagem prioritária de
469, por regra reproduzível e evidência que a distinga de leituras concorrentes;
se isso não for identificável, delimitar precisamente o que os dados permitem
concluir e qual evidência falta.**

Preferência por inglês; outra língua requer justificativa verificável.
Avar Tar, Knightmare e Chayenne permanecem os alvos de interesse. Os livros
podem ser a base principal de descoberta de estrutura/chave; isso não exige
traduzir todos nem supor um único processo autoral. Utilidade para quests é
resultado secundário, não substitui a tradução pedida.

Origem sem texto só pode ser afirmada com evidência verificável da produção
na fonte/versão em questão. Ausência de sinal ou de sucesso em decifradores
não decide essa proposição. Um ciclo inconclusivo é uma conclusão válida,
não um sucesso fictício nem convite a outra variante automática.

## 1. Fechar a linha atual e publicar o estado — concluída nesta revisão

- Preservar e verificar R49, já iniciada: espaço final opcional e tabela
  compartilhada. Resultado: incompatibilidade conjunta no modelo/léxico,
  nenhuma tradução. Não estender o negativo de Avar a regras não testadas.
- Suspender como prioridade novas variantes de prefixos, espaços, direções,
  alfabetos e aumento de orçamento. Melhor pontuação não reabre a linha.
- Entregar README curto, [estado do conhecimento](knowledge_state.md),
  avaliação das críticas, memória e relatório. Preservar o histórico integral.

## 2. Auditar informação e representações — entregue em 5/12/2026

[Relatório da execução](information_audit_v5.md): mapa de dependências,
originais XLSX conferidos, reutilização raw e catálogo/desenho de capacidade.
O novo classificador de origem não foi implementado nem aplicado; as medidas
estatísticas são descritivas. A etapa 3 foi entregue posteriormente no mesmo dia.

Escopo fixado para esta etapa, preservado abaixo:

1. **Mapa de dependências.** Quais conclusões usam dígitos brutos, códigos
   importados, rótulos ou alegações inglesas externas? Recuperar, se disponíveis
   nos commits/fontes registrados, os XLSX LFS; confrontar valores com JSON/CSV.
   Se indisponíveis, registrar a lacuna sem repetir indefinidamente downloads.
   Consistência da planilha não autentica tokenização ou semântica.
2. **Mapa de reutilização nos dígitos brutos.** Consolidar R1/R11/R12/R16/R29:
   motivos, contextos diferentes, coberturas nos limiares 8/12/16/24 e fronteiras.
   Relatar unidades distintas e dependências, sem inventar um único “n efetivo”.
   Os 58 dígitos da máscara histórica não são todo o conteúdo distinto.
3. **Lacunas estatísticas e protocolo de capacidade.** Reutilizar medições
   existentes. Pré-fixar poucas estatísticas: entropia condicional de ordens
   1/2, repetições em distâncias definidas e transições em layouts de teclado
   justificados. Comparar prosa cifrada com/sem cópia, geração numérica com
   motivos copiados, Markov e permutações que preservem a estrutura pertinente.
   Um passeio simulado em teclado é só esse modelo; sem amostras humanas
   independentes não chamá-lo de modelo validado de digitação humana.

Medir capacidade de distinguir **esses processos conhecidos** antes de inferir
algo sobre o jogo. Incluir processos textuais fora da família prevista;
reportar matriz de confusão, efeito, incerteza e custo de seleção. Separar
controles de desenvolvimento dos de avaliação. Os dados reais já são conhecidos;
uma nova divisão não recria cegamento. Chayenne não é validação independente dos livros.

**Parada:** publicar o mapa e lacunas. Se o diagnóstico não distingue controles,
não classificar o jogo como textual/não textual. No máximo uma revisão motivada
com novos controles; não ajustar até obter o rótulo desejado.

## 3. Buscar restrições externas com perguntas específicas — entregue em 5/12/2026

[Proveniência e limites de acesso](provenance_v5.md): três lacunas examinadas,
fichas/contexto e concordância publicados, sem restrição semântica nova.
Perguntas de autoria preparadas, nenhum contato enviado. Escopo original:

Reaproveitar o catálogo histórico; não fazer outra varredura genérica de lore.
Para cada alvo, produzir ficha de transcrição, versão, fonte mais antiga
recuperada, inglês ao redor e cópias. Priorizar lacunas capazes de reduzir
alternativas: procedimento de autoria, texto-base citado, delimitação de
mensagem, regra de indexação ou equivalência semântica explícita.

Concordância pesquisável: motivo → livros/falas → contexto → localização
**atestada** → versão/fonte. Separar localização desconhecida de ausente.
`book_positions.json` contém offsets textuais, não coordenadas (R9).
Só testar associação por área quando houver localização confiável e controle
das cópias. Resposta de NPC a número demonstra interação; não demonstra por si
tradução ou gatilho secreto de quest.

Pergunta de autoria a preparar: “Para esta sequência, nesta fonte/versão,
havia um texto-base recuperável, houve colagem/geração sem texto, ou a informação
nunca foi definida? É possível fornecer exemplo ou descrever o procedimento?”
Uma resposta genérica sobre mistérios não resolve especificamente 469.
Não enviar contatos sem instrução expressa do usuário.

**Limite:** uma busca dirigida por lacuna, até três caminhos de fonte/arquivo,
com registro de acesso/resultado; não repetir sem URL, versão ou evidência nova.
Ausência de documento não prova ausência de mensagem. Encontrada evidência
suficiente, interromper busca ampla.

## 4. Escolher no máximo um mecanismo discriminante — não acionada neste ciclo

A auditoria e a pesquisa dirigida não identificaram condição concreta de entrada.
Não foi iniciada outra cifra nem aplicado um classificador novo de origem.

Só abrir outro experimento quando houver ao menos um: restrição externa nova;
previsão estrutural ainda não testada que diferencie modelos; ou ganho de
recuperação previamente demonstrado em controles adequados. Não exigir glosa
oficial: hipóteses próprias continuam autorizadas.

| Possibilidade | Exigência para investir |
| --- | --- |
| Emissão por módulos/contextos com cópia | Predizer comportamento em contextos diferentes e distinguir de R7–18; cópias não são replicações semânticas. |
| Cinco canais/tuplas de Honeminas | Ordem, agrupamento e operação fixados por pista verificável; cinco olhos ou produto escalar 83 não definem chave. |
| Cifra de livro | Texto-base, edição, ordem e índices fixados antes da busca de inglês; controlar seleção entre livros. |
| Hash/identificador | Função, formato e pares/contextos verificáveis; baixa prioridade sem isso. Não existe inversão genérica para revelar prosa. |
| Hellgate e 3478 | Medições/história ou mecanismo novo. 3×3/4×4/5×5 já estudadas; nenhuma borda inventada ou BEHOLDER/BONELORD presumido como tradução. |

Qualificar antes em mensagens conhecidas com tamanho, repetição, cópia e
fronteiras comparáveis. Piso operacional para investir em seleção de plaintext:
**24/30 recuperações exatas por perfil relevante**, com intervalo de confiança
e ambiguidades. Esse piso não torna a leitura real confiável. Incluir positivos
fora da família para delimitar alcance. Um método abaixo do piso ainda pode
fornecer prova exata delimitada, mas não justifica outra busca por escore no alvo curto.

Congelar aceitação de candidatas, orçamento, testes nulos e multiplicidade
antes dos ajustes. Pelo menos 99 nulos por família escolhida repetem **toda**
a seleção, dentro do orçamento fixado. Não reduzir rigor após o resultado.
Custos de chave/exceções devem ter unidades comparáveis; “parâmetros < dígitos”
não é critério de tradução.

**Parada:** uma abordagem principal e no máximo uma extensão motivada. Palavra
interessante ou escore maior não justificam continuação. Sem capacidade ou
restrição nova, não há obrigação de abrir R50. Publicar o que reabriria a linha;
não trocar pesquisa ilimitada de cifras por pesquisa documental ilimitada.

## 5. Adjudicar por fonte e encerrar o ciclo — entregue em 5/12/2026

[Decisão por alvo](cycle_v5_decision.md): inconclusivo com limites identificados.
Nenhuma leitura confiável e nenhuma produção sem texto demonstradas. Categorias
de adjudicação preservadas:

- **Tradução sustentada:** trecho integral, regra explícita, alternativas,
  controles e confirmação por restrição não usada na escolha. Lore sozinha não basta.
- **Candidata ambígua:** leitura literal, chave e alternativas publicadas;
  não completar palavras para produzir uma história.
- **Incompatível na família:** prova completa com premissas explícitas.
- **Origem sem texto demonstrada:** produção verificável com fonte/versão/escopo;
  não extrapolar a outras falas.
- **Inconclusivo com limite identificado:** poder insuficiente, busca limitada,
  ambiguidade ou informação discriminante ausente. Encerrar aqui sem gatilho concreto.

Nenhum novo dado/capacidade → nenhum novo ataque da mesma linha. A missão
permanece registrada; continuidade operacional exige uma condição da etapa 4.
Cada entrega distingue execução, hipótese aberta e próxima ação.

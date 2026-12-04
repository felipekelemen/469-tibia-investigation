# Avaliação das críticas externas — 4 de dezembro de 2026

As três avaliações foram fornecidas pelo usuário. Confrontamos suas afirmações
com os arquivos do projeto; não verificamos a identidade dos avaliadores nem
sua alegação de leitura integral. Base publicada: `5e9644aac011578ec4e2bf66702c8a995f089dc5`
(R48), acrescida dos resultados da R49 que já estava em execução. Não abrimos
outra família de cifras.

A crítica central procede: rigor de implementação e muitas exclusões locais
não garantem progresso na identificação de uma tradução. As R44–48 ampliaram
sucessivamente as leituras possíveis sem resolver a ambiguidade dos alvos
curtos. Cabia interromper essa sequência mais cedo e exigir uma restrição ou
capacidade discriminante nova. Assumimos esse problema de priorização.

Preservamos o objetivo solicitado diretamente pelo usuário: **uma tradução
local de alta confiança de uma passagem prioritária**. Contexto de quests é
uma entrega secundária útil; não substitui esse objetivo por inferência dos
pareceres. Também não prometemos demonstrar ausência universal de tradução.

## O que procede e o que precisa de correção

| Avaliação | Parecer e evidência | Decisão |
| --- | --- | --- |
| Controles, certificados e negativos são pontos fortes | Sim. Testes de software e reprodução interna não confirmam tradução nem constituem revisão por terceiros. Não temos base para “mais rigoroso já feito”. | Medir avanço por informação discriminante, não quantidade de rodadas/testes. |
| Knightmare é curto e admite leituras demais | Correto nos modelos testados. Na R48: recuperação exata 1/10 e 0/10; todos os 38 nulos têm testemunhas lexicais. | Suspender buscas isoladas por melhor pontuação; preservar como alvo de validação de regras com mais restrições. |
| Baixa recuperação torna qualquer teste real inútil | Excessivo. Fracasso heurístico tem pouca força; uma prova completa ainda exclui a família finita declarada. | Separar seleção correta de plaintext e certificado de contradição. |
| Só os livros têm dados úteis | São a melhor base para muitas análises, mas Avar e restrições externas também informam. Os livros não são 70 réplicas independentes. | Descoberta estrutural nos livros, conclusões por fonte; não presumir chave comum. |
| Só restam 58 dígitos de informação | Incorreto. Restam três trechos de pelo menos 12 dígitos nos livros 56–69 depois de mascarar posições cobertas por 12-gramas dos livros 0–55. Não é informação total ou tamanho amostral efetivo. [Corpus](corpus.md). | Relatar cobertura por limiar/divisão e unidades distintas. |
| Tudo depende dos 99 códigos/14 rótulos | Incorreto. A camada importada é condicional e XLSX não foram materializados; R44–46 partem dos grupos numéricos e R47–49 dos dígitos brutos das falas, sem esse mapa. | Auditar dependências por representação, sem invalidar ataques que não a utilizam. [R44](round44.md), [R47](round47.md). |
| É preciso descobrir ou provar única a tokenização | Questão válida, parcialmente estudada nas R7–12 e R16–18. Unicidade só pode ser demonstrada numa classe definida. | Consolidar ambiguidades, rastrear XLSX/CSV e evitar segmentação escolhida por fluência. |
| Estatística/cópia/geração foram ignoradas | Não: R3–5, R11–12, R17–18, R24–25 e R29 abordam isso. R29 falhou nos controles e não classificou o jogo. | Reutilizar o histórico; estudar lacunas concretas. Não identificamos modelo calibrado de digitação nos artefatos examinados. |
| Ausência de sinal acima de humano/PRNG prova ausência de texto | Não. Texto cifrado pode parecer aleatório; cópia/números inventados podem ser estruturados. Não rejeitar um nulo não demonstra equivalência nem intenção autoral. | Comparar processos delimitados, sem detector universal de significado. [R29](round29.md). |
| Menos parâmetros que o tamanho da mensagem basta | Não: parâmetros e dígitos não têm a mesma unidade. Chave, modelo, seleção e exceções precisam de custos comparáveis, por exemplo em bits. Mesmo isso não demonstra semântica. | Complexidade como penalidade, não prova de tradução. R29 contém contraexemplos. |
| Matriz posterior singular porque det = −18 | Não sobre reais/racionais. Não é invertível mod 26/10 porque o determinante não é coprimo dos módulos; é invertível mod 29, já testado na R2. | Exclusões por módulo/mecanismo, não de toda transformação matricial. |
| Cinco canais, cifra de livro e hashes são alternativas novas | Possibilidades, não evidências. Matrizes 3×3/4×4/5×5 tiveram 1.860 configurações na R15; Honeminas não define decoder. As demais precisam de ordem, unidades, texto-base ou função concretos. | Exigir previsão que possa falhar; hash genérico em baixa prioridade. |
| R30 foi ignorada e v4 abriu R36–48 | Cronologia incorreta: v4 foi solicitado após R43; R36–43 incluem auditorias úteis. O usuário dispensou tradutor universal e glosa prévia. A crítica ao retorno de R44–48 permanece válida. | Acrescentar parada sem restaurar exigência absoluta de tradução oficial. |
| 3478 equivale a BEHOLDER/BONELORD | Nome contextual documentado; grafia inglesa literal, ID interno e chave não demonstrados. [R25](round25.md), [R37](round37.md). | Separar enunciados. Preservar `4378` de Avar. |
| R40/R42 refutam traduções comunitárias | R40 contradiz as operações publicadas; R42 exclui código fixo não vazio por letra para dois pares alegados. Não refuta todo mecanismo imaginável. | Publicar escopo exato. |
| Proveniência, contexto de quest e página simples têm valor | Sim. Uma busca rápida ou transcript incompleto não prova inexistência de quest. | Concordância com procedência e README resumido. |

## Encerramento da rodada em andamento

A [R49](round49.md) admite espaço final opcional e ajusta conjuntamente
Chayenne/Knightmare. A recuperação dos pares sintéticos sobe para 7/10 em cada
desenho, sem tradução real. As 1.260 estruturas conjuntas são incompatíveis
no modelo/léxico; os 362 ajustes lexicais têm domínio vazio confirmado por
outro verificador. Encerra-se a prioridade dessa linha, sem criar R50 automaticamente.

## Decisão operacional

O [plano v5](mission_plan_v5.md) fixa cinco etapas: fechamento, auditoria de
informação/representações, proveniência/contexto, experimento discriminante
condicionado e adjudicação. A primeira está entregue; as demais têm condições
explícitas. Não são uma promessa de quatro novos ataques.

Não enviamos contatos a CipSoft, autores ou fansites. Uma pergunta de autoria
será preparada com fonte, versão e escopo; envio depende de instrução expressa
do usuário. A pesquisa de material já publicado pode prosseguir.

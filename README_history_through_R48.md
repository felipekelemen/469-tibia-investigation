<!-- Snapshot histórico do README até R48. Orientação atual no README.md. -->
# 469-tibia-investigation — investigação reproduzível

**Estado: 48 rodadas registradas; resultado inconclusivo. Nenhuma tradução verificável encontrada.**
Não afirmamos que o corpus é indecifrável nem que qualquer solução comunitária
foi confirmada. O objetivo atual é descobrir leituras locais de alta confiança
para as falas e passagens prioritárias, com regras reproduzíveis. Não exigimos
um tradutor universal nem uma glosa oficial prévia para iniciar os ataques.

Destino público: https://github.com/felipekelemen/469-tibia-investigation

**Continuidade:** [memória da missão](docs/mission_memory.md) e
[memória da sessão](docs/session_memory.md), indicadas também em [AGENTS.md](AGENTS.md).

**Orientação atual:** [plano v4](docs/mission_plan_v4.md),
[rodada 48](docs/round48.md) e [progresso](data/plan_progress_round48.json).
A revisão aceita hipóteses próprias sem dependência de uma tradução oficial;
uma leitura local precisa vencer ambiguidades e controles. Negativos continuam
delimitados às famílias testadas. O [dossiê v3](docs/mission_conclusion_v3.md) e o
[plano v3](docs/mission_plan_v3.md) preservam o fechamento do ciclo anterior;
suas condições de reabertura não são requisitos do plano atual.

A R36 contou o valor condicional de uma palavra
autenticada; a [rodada 37](docs/round37.md) rastreia e testa associações publicadas,
sem obter uma âncora autoral nem reabrir M1. A [rodada 38](docs/round38.md)
fecha o exame condicional de FOOL com enumeração completa e transferência.
A [rodada 39](docs/round39.md) encontrou `345 → knowledge` numa ilustração do
código histórico Culper, sem identificar o anexo do fórum ou autenticar o sentido
em Tibia. O teste numérico dessa faixa não produziu tradução.
A [rodada 40](docs/round40.md) reproduz e contradiz uma alegação publicada
de tradução por inversa de Hellgate, com certificados e execução dos scripts.
A [rodada 41](docs/round41.md) identifica no corpus os números de duas alegações
históricas, sem autenticar o inglês; dois verificadores falham na qualificação.
A [rodada 42](docs/round42.md) qualifica um verificador diferente e exclui o
código fixo não vazio por letra para os dois pares alegados, com certificados.
A [rodada 43](docs/round43.md) audita a alegação do fator 13 em Avar Tar com
2.997 controles e amplia a leitura das entrevistas, sem obter um decodificador.
O lote 24–30 foi executado, mas os objetivos científicos não foram todos atingidos
e nem todas as buscas antigas foram completadas. As R31–33 acrescentaram fontes
e contagem exata. O ciclo v3 adjudicou **seis etapas**, com limites
de busca e critérios de conclusão por fonte: tradução validada, origem sem texto
documentada ou resultado inconclusivo. Não promete uma resposta binária sem evidência.
Prioridade atual: Avar Tar, Knightmare e Chayenne, seguida de passagens dos
livros. 3478 e Hellgate entram quando acrescentam restrições ou mecanismos
concretos. No ciclo v3, E1 e E2 foram executadas nas R34–35; E3–E5 não foram
acionadas porque suas dependências não foram satisfeitas. E6 encerra o ciclo
com reprodução e decisão I; isso não prova impossibilidade de tradução.
[Progresso anterior](data/plan_progress_round43.json),
[plano v2 histórico](docs/mission_plan_v2.md) e
[formato de resultados e candidatas](docs/round_report_template_v2.md).

**Publicado:** corpus normalizado, código, testes e resultados das 46 rodadas
disponíveis neste repositório. O acesso de escrita foi confirmado após nova reconexão.

A [rodada 48](docs/round48.md) testa uma célula como espaço codificado.
Avar é incompatível com essa regra estrita e o léxico fixado, com checagem
independente. Chayenne e Knightmare admitem milhares de leituras lexicais,
sem tradução confiável. A estrutura também impede uma chave compartilhada
entre essas duas fontes enquanto espaços no fim forem proibidos. Foram
executados 60 positivos, 114 controles e 71.087 buscas lexicais.
A reprodução completa confirmou resultados idênticos e **408 testes passaram**.

A [rodada 47](docs/round47.md) testa 45 tabelas com códigos de um ou dois
dígitos por letra. Recupera 8/10 textos longos, 1/10 intermediários e 0/10
curtos nos controles positivos, com limites de representatividade. Nenhuma
fala real recebe tradução confiável; 114 controles repetem a busca completa.
3478 não pode emitir diretamente os nomes de oito letras nessa família.
Uma correção de gravação JSON foi registrada sem alterar o ataque.
A reprodução completa da R47 confirmou resultados idênticos e **398 testes passaram**.

A [rodada 46](docs/round46.md) permite palavras atravessarem as fronteiras
entre blocos numéricos. Recuperou todas as letras em 17/20 controles longos
por configuração, com 99,72% por caractere, mas nenhum dos controles curtos.
Avar e Knightmare continuam sem leitura coerente; 7/19 e 6/19 controles de
Avar, e 3/19 e 5/19 de Knightmare, igualam ou superam as pontuações reais.
As duas buscas também convergem em três controles longos com leitura errada:
estabilidade não autentica tradução. Chayenne permanece idêntica à R45.
Reprodução: `make round46` / `make round46-full`.
Reprodução em cópia pública concluída: **391 testes passaram**.

A [rodada 45](docs/round45.md) permite múltiplas palavras dentro de cada grupo
numérico, com alfabeto compartilhado e busca heurística. Recuperou todas as
letras em 37/40 ajustes longos, que reutilizam dez textos, mas apenas 4/40 no
perfil Chayenne e 1/40 no perfil Knightmare. Nenhuma fala real foi traduzida.
Chayenne pontua acima de todos os 19 controles uniformes e abaixo de dois dos
19 embaralhamentos que preservam seus dígitos; a frase é incoerente e as
buscas discordam. Isso não demonstra significado. Foram 114 controles com
a mesma seleção de variantes, duas correções de gravação/conferência
documentadas e nenhuma alteração às saídas reais originalmente salvas.
Reprodução: `make round45` / `make round45-full`.
Reprodução em cópia pública concluída: **386 testes passaram**.

A [rodada 44](docs/round44.md) ataca inteiros como palavras em base26, com
qualquer permutação do alfabeto. Avar é incompatível nas quatro variantes;
Knightmare admite pelo menos 1.000 leituras lexicais em cada variante canônica.
Os 198 controles de Knightmare também admitem alguma leitura, sem distinção
positiva da fala real. O ataque recuperou como primeira saída 17/20 controles
longos por configuração e 0/20 curtos, com a ambiguidade registrada. Uma segunda
implementação confirmou os quatro negativos de Avar. Nenhuma tradução nova.
Reprodução: `make round44` / `make round44-full`.
Reprodução em cópia pública concluída: **380 testes passaram**.

A [rodada 43](docs/round43.md) confirmou quatro múltiplos de 13 no poema de
Avar Tar. Reordenar seus 20 grupos dá probabilidade exata de **20%** de o 13º
ser um desses múltiplos. **205/999** controles que conservam os dígitos e as
repetições também têm pelo menos quatro múltiplos. Foram três ensembles de
999 controles, todos examinados nos 99 divisores de 2 a 100; a escolha entre
divisores não sustenta a alegação de eliminar coincidência. Três entrevistas
antigas foram relidas integralmente, sem nova regra ou par número–inglês.
Nenhuma tradução candidata. Reprodução: `make round43` / `make round43-full`.
Reprodução integral em cópia pública concluída: **370 testes passaram**.

A [rodada 42](docs/round42.md) resolveu as 60 codificações positivas antigas,
60 novas e 12 casos especiais; concordou com enumeração independente em
7.905 casos pequenos. As frases exatas alegadas para Khundahamar e minotauros
são incompatíveis com imagens fixas não vazias de letras, sem mudar palavras
ou sua ordem. Uma segunda implementação confirmou os negativos, cobrindo
117 e 175 pares de comprimentos nas extremidades. Os 396 controles também
foram incompatíveis; nenhuma busca ficou limitada. Isso não exclui sistemas
por palavra ou escolhas variáveis por ocorrência. Nenhuma tradução nova.
Reprodução: `make round42` / `make round42-full`.
Reprodução integral em cópia pública concluída: **365 testes passaram**.

A [rodada 41](docs/round41.md) confirmou que os 137 dígitos atribuídos a
Khundahamar são todo o livro ID `12` e reaparecem nos IDs `21` e `26`; a alegação
sobre minotauros cita todo o ID `38`. Os significados ingleses permanecem sem
autenticação. Dois verificadores condicionais resolveram **25/30** e **29/30**
codificações positivas, abaixo do critério fixado; os demais casos atingiram o
limite, sem demonstrar incompatibilidade. Foram 400 comparações com enumeração
independente em casos pequenos. Nenhum ajuste das alegações reais nem os 396
controles grandes planejados foram ativados. Reprodução:
`make round41` / `make round41-full`.
Reprodução em cópia pública concluída: **358 testes passaram**.

A [rodada 40](docs/round40.md) testou os dois scripts publicados na issue18 de
s2ward/469. Nenhum produz a frase inglesa atribuída a Knightmare. A suposta
inversa não é inversa de nenhuma das duas matrizes de Hellgate, inclusive
módulo qualquer inteiro maior que1. A coordenada78 das imagens está fora da
grade5×5 nas quatro convenções verificadas. Foram426 comparações entre
implementações e792 controles, avaliados nas duas versões;198 avaliações
falham por estouro de inteiro. Nenhuma tradução nova. Reprodução: `make round40`.
Replay público concluído: **350 testes passaram**.

A [rodada 39](docs/round39.md) confirmou visualmente `345 → knowledge` numa
ilustração histórica; a transcrição de Mount Vernon registra `345 → know`.
A identidade da imagem citada em 2012 permanece desconhecida. Na faixa numérica
de 1 a 763, nenhuma mensagem prioritária cabe como um código por grupo.
Permitir cortes não resolve o `0` isolado de Knightmare e deixa muitas escolhas
em Avar Tar e Chayenne; **427/792 controles** também admitem cortes.
Passaram 200 comparações com enumeração independente dos cortes e quatro
controles positivos. Nenhuma tradução candidata. Reprodução: `make round39`.
Replay em cópia pública concluído: **344 testes passaram**.

A [rodada 38](docs/round38.md) enumerou todas as **3.976 chaves** condicionadas
por `345 → FOOL`. Todas dão `3466 → FORR/FOSS` e forçam `453 → OOLF` em Avar Tar,
sem palavra ou segmentação no léxico; preencher o dígito2 não corrige esse impedimento.
Dos **597 controles**, 561 terminaram e 36 atingiram o limite de busca; 39 dos
concluídos admitem chaves e um admite 4.268. As contagens não autenticam significado.
Passaram 70 comparações exaustivas de conjuntos de chaves em casos pequenos.
Nenhuma nova tradução validada. Reprodução: `make round38` / `make round38-full`.
Replay completo em cópia pública concluído: **341 testes passaram**.

A [rodada 37](docs/round37.md) rastreou três associações de Knightmare em
12 consultas. A imagem citada em 2012 para `345 → knowledge` não foi recuperada.
Na família fixa de 1–3 letras por dígito, KNOWLEDGE e WIT deixam zero chaves;
`345 → fool` deixa **3.976**, contra zero nos cinco embaralhamentos antigos.
Essa comparação posterior não autentica significado. A tabela comunitária por
pares produz literalmente `BE A TIV TAN BE * VF`; a leitura inglesa ajustada
exige escolhas entre **6.469.632 sequências** nas regras relaxadas enumeradas.
Nenhuma nova tradução validada. Reprodução: `make round37` / `make round37-full`.
Replay em cópia pública concluído: **337 testes passaram**.

A [rodada 36](docs/round36.md) particionou as 153.174.074 chaves de Knightmare
por todos os significados lexicais de cada grupo. Conhecer somente um dos
primeiros seis grupos nunca determina toda a fala nesse modelo. Para `345`,
131 palavras condicionantes deixam chave única, mas suas saídas não fornecem
uma frase inglesa coerente; unicidade condicional também aparece nos cinco
embaralhamentos. Passaram 60 comparações por enumeração direta e 22 contagens
independentes. O resultado prioriza `345` pelo pior caso e `90871` sob pesos
uniformes artificiais, sem atribuir significado a nenhum deles.
Reprodução: `make round36` / `make round36-full`.
O replay integral em cópia pública limpa concordou e **333 testes passaram**.

A [rodada 35](docs/round35.md) testou duas configurações de busca com pontuação
de inglês: **0/30 trechos naturais recuperados em cada uma**, predominantemente
por limites de busca. Um diagnóstico com resposta conhecida encontrou outras
chaves com pontuação igual ou melhor e transferência diferente em **55/60 casos**;
84 testemunhas foram conferidas por implementação separada. São controles
sintéticos, não traduções do jogo. Nenhum ajuste novo de Avar Tar, Knightmare
ou Chayenne foi autorizado pelo critério de qualificação. Auditoria:
`make round35`; repetição integral: `make round35-full`.
Reprodução em cópia pública limpa concluída: **330 testes passaram**, todos
os 480 casos foram repetidos e os 903 arquivos do snapshot permaneceram
intactos. Conferência do encerramento: `make mission-audit`.

A [rodada 34](docs/round34.md) concluiu E1 com 20 consultas e 27 operações
de leitura/captura. Os três branches upstream permanecem nos mesmos commits.
Foi recuperada outra referência à matriz antiga, em post com data exibida
de janeiro de 2009, sem autenticar a medição ou a transição física. A atribuição
de dicionário permanece comunitária, sem fonte original recuperada.
Nenhum novo par numérico–inglês, processo autoral ou candidato a tradução.
Auditoria offline: `make round34`; a qualificação E2 foi concluída na R35.

A [rodada 33](docs/round33.md) fechou a busca antes limitada de Knightmare:
**153.174.074 chaves lexicais** na regra de uma a três letras por dígito.
Duas implementações concordam no total; ele não conta traduções ou frases
necessariamente distintas. Dos 51 ajustes, 44 foram completos e sete atingiram
o limite de tabela. Dezoito dos 19 embaralhamentos também admitem chaves.
Nenhuma tradução candidata nova. Replay: `make round33`; todos os ajustes:
`make round33-full`.
Passaram 326 testes e o replay principal em uma cópia somente com arquivos públicos.

A [rodada 32](docs/round32.md) recuperou as entrevistas originais BomDiaTibia
e TibiaEvents em quatro capturas históricas. Confirmou a atribuição sobre
um tradutor com mais olhos e o contexto de recusa em decidir entre teorias;
nenhuma operação de decodificação foi especificada. Foram 16 consultas e
21 GETs. A atribuição sobre um dicionário continua não verificada. Não houve
nova resposta numérica nem tradução candidata. Replay: `make round32`.
Passaram 317 testes e o replay sem capturas privadas.

A [rodada 31](docs/round31.md) executou uma busca limitada de fontes: 24 consultas,
16 operações de página e oito capturas HTTP. A entrevista de Teyrata não contém
uma resposta numérica; a de Knightmare de 2014 não decide entre texto cifrado
e números sem texto. A resposta conhecida de Chayenne foi reconferida, sem
uma equivalência inglesa nova. Não houve novo material numérico para acionar
os testes condicionais de cifras. Os três últimos commits upstream listados
coincidem com os da R24. Auditoria offline: `make round31`.

A [trigésima rodada](docs/round30.md) fecha o lote com auditoria e reprodução,
sem uma nova busca de cifras. Conferiu 636 referências em 48 manifestos e
reproduziu os 70 livros e 5.729 símbolos a partir dos arquivos originais agora
incluídos no repositório. Oito procedimentos passaram em uma cópia limpa,
incluindo as rodadas 28/29 completas; 301 testes passaram na árvore final.
Nenhuma tradução ou origem original sem texto foi demonstrada. A busca de
Knightmare ainda limitada naquele fechamento foi concluída depois, na R33;
3478 e Hellgate mantêm conclusões
restritas às evidências. Veja o [balanço das30rodadas](docs/rounds_01_30_review.md)
e os [próximos dados discriminantes](docs/round30.md#próximos-experimentos-com-maior-valor-informativo).
Replay de fechamento: `make round30`. A missão de decifração permanece aberta.

A [vigésima nona rodada](docs/round29.md) comparou modelos textuais, numéricos
e mistos em 240 corpora sintéticos, com chaves, dicionários, programas e
exceções pagos. O custo total escolheu o modelo numérico até nos 60 controles
de inglês da família prevista, embora a chave verdadeira tenha sido recuperada
em todos. A previsão reservada também falhou em distinguir os perfis
embaralhados e as cifras fora da família. Nenhuma regra se qualificou para
atribuir origem a 469. Uma implementação independente conferiu 50.400 custos
de documento/modelo; os 240 ajustes foram reproduzidos e passaram 293 testes.
Nenhuma tradução nova. Replay: `make round29`; completo: `make round29-full`.

A [vigésima oitava rodada](docs/round28.md) tratou os grupos decimais como
inteiros em bases alfabéticas 26/27, com alfabetos afins: 1.872 configurações
por fonte. Nenhuma explica integralmente Avar Tar, Knightmare ou Chayenne no
léxico fixado; uma implementação independente confirmou os 7.488 casos reais
de chave. Nos controles com a família fornecida, 532/540 ajustes recuperaram
a chave e todas as letras reservadas, mas isso não qualifica um detector de
inglês geral. Dos 396 conjuntos de controles aleatórios/estruturais, 106
admitiram algum encaixe lexical completo, sem validar significado. Não houve
tradução nova. Passaram 279 testes; replay: `make round28`; repetição de todos
os ajustes positivos e controles: `make round28-full`.

A [vigésima sétima rodada](docs/round27.md) executou 120 ajustes sintéticos de
recuperação de chave e 30 comparações com o solver anterior. Nenhum cenário
atingiu a meta de 27/30: foram 17/30 com mais contexto, 4/30 com sete grupos,
13/30 com dígitos homofônicos e 0/30 no controle com dígito ausente. Houve
abstenção nas ambiguidades e nenhum erro certificado. Mesmo com chave verdadeira,
120/150 mensagens concatenadas admitem várias divisões lexicais. Isso não prova
que 469 seja sem texto. Nenhuma tradução nova; replay: `make round27`;
reajuste integral com o mesmo orçamento: `make round27-full`. Passaram 265
testes automatizados; eles não substituem a qualificação de recuperação.

A [vigésima sexta rodada](docs/round26.md) adjudicou as matrizes 3×3, 4×4 e 5×5.
As lacunas históricas permanecem. Um teste novo deriva as condições para trocar
a chave de Hill sem alterar plaintext e criptograma; os blocos atuais não as
satisfazem nas representações fixadas, mas faltam versões históricas pareadas
para avaliar essa hipótese no jogo. Não houve tradução. Foram conferidos 90
controles sintéticos e passaram 249 testes de software. Replay: `make round26`.

A [vigésima quinta rodada](docs/round25.md) recuperou revisões de2012/2023 da
wiki que documentam3478 como nome da criatura. O teste ampliado dos anagramas,
com28 pares de fontes, sete famílias e29.997 controles, não identifica significado:
a cauda do máximo chega a0,0906 quando os grupos existentes são redistribuídos.
Hipóteses de nome, palavra, ID interno, chave e história foram adjudicadas
separadamente. Nenhuma tradução validada;243 testes de software passaram.
Replay offline: `make round25`.

A [vigésima quarta rodada](docs/round24.md) auditou fontes e alegações públicas.
Reproduziu a compressão dos70 livros e três saídas de uma tabela comunitária,
sem validar sua tradução. Os pares3478/4378 e345/453 entre Avar Tar e Knightmare
são raros nos controles testados, mas foram selecionados previamente e não
fornecem significado. A busca não encontrou um novo par inglês469 atestado.
Replay offline: `make round24`;236 testes de software passaram.

A [vigésima terceira rodada](docs/round23.md) acrescentou um dicionário externo
de grafias e pronúncias e testou quatro regras de unidades por dígito. Os
resultados distinguem incompatibilidades exatas, buscas limitadas e múltiplas
leituras lexicais. A recuperação sintética de chaves permanece inconclusiva;
nenhuma tradução foi validada. Replay offline: `make round23`.

A [vigésima segunda rodada](docs/round22.md) concluiu os 12 casos de Chayenne
que atingiram limites na rodada anterior. A busca exaustiva, com poda exata,
não encontrou chave para ambas as partes; os 38 controles correspondentes
também foram concluídos. As 360 fixtures preservaram a chave verdadeira,
mas muitas mantêm ambiguidades. Nenhuma tradução foi validada.
Replay offline: `make round22` (requer `g++` com C++17).

A [vigésima primeira rodada](docs/round21.md) testou 96 configurações de chave
periódica, reinício por palavra e dependência do dígito anterior. Recuperou
678/692 palavras reservadas presentes no vocabulário dos controles, sem
previsões únicas erradas. Avar Tar e Knightmare não admitiram chave; Chayenne
tem 84 buscas completas sem chave e 12 limitadas, ainda inconclusivas.
Nenhuma tradução foi validada. Replay: `make round21`.

A [vigésima rodada](docs/round20.md) priorizou Avar Tar, Knightmare e Chayenne:
sete codecs decimais de letras com troca fixa dos dígitos, incluindo busca sem
espaços internos para Chayenne. Os 490 controles sintéticos preservaram as
chaves verdadeiras; os três textos reais não admitiram chave no vocabulário e
nas famílias testadas. Todos os ajustes reais terminaram sem truncamento.
Nenhuma tradução foi validada. Replay: `make round20`.

A [décima nona rodada](docs/round19.md) rejeitou as seis projeções diretas de
uma tabela pública como explicação da relação 737→469 da foto numérica.
Recuperou também a fronteira 36+13 da fala de Chayenne por correspondências
com os livros. Esse resultado mecânico já era alegado publicamente; controles
com cópias também recuperam fronteiras únicas frequentemente, sem significado
inglês. Nenhuma tradução foi promovida. Replay: `make round19`.

A [décima oitava rodada](docs/round18.md) executou 750 inferências exatas em
uma família de candidatos fornecida: novas combinações e molduras válidas
reduzem a ambiguidade; mais cópias dos mesmos pares não reduzem. Esse resultado
restrito não autoriza um decoder de 469. Nas falas reais, o modelo mecânico
testado ainda permite 9.600 parses para Knightmare com os espaços preservados,
sem identificar significados ingleses. A busca limitada de fontes não trouxe
um novo par semântico aceito.

A [décima sétima rodada](docs/round17.md) testou a aprendizagem de unidades com
vocabulário oculto, com seleção em desenvolvimento e qualificação em dois
autores novos. Nenhum dos três métodos passou nos controles com cópias;
a aplicação ao jogo ficou bloqueada pelo gate. Um contraexemplo com duas
chaves de 64 unidades mostra fronteiras diferentes com os mesmos dados,
cardinalidade, frequências e custo de descrição. Não é prova sobre a origem
de 469 nem ausência de significado.

A [décima sexta rodada](docs/round16.md) verificou 45 grupos numéricos como
unidades de um dicionário: são unicamente decodificáveis, mas não segmentam
nenhum livro inteiro. Os pequenos ganhos do codec desaparecem ao retirar os
gritos já copiados. Certificados mostram que o grito de 20 dígitos termina
dentro de um código importado nas seis cópias, com dois streams circundantes
diferentes. Nenhum significado inglês foi inferido.

A [décima quinta rodada](docs/round15.md) executou 1.860 configurações para
matrizes 3×3, 4×4 e 5×5, com BEHOLDER/BONELORD e a sequência periódica 3478.
Recuperou exatamente os 150 controles ingleses, mas não produziu tradução
dos livros ou falas. Chaves 5×5 foram senhas explicitamente conjecturadas:
não há 25 contagens autenticadas da sala. Uma leitura de 3478 por dígrafos
também foi testada, sem evidência independente de significado.

A [décima quarta rodada](docs/round14.md) recuperou a tabela antiga em páginas
arquivadas de 2008, com payloads conferidos no CDX. Relatos atribuídos a abril
de 2010 já descrevem o bloco visível posterior, enfraquecendo a coincidência
com a renomeação de agosto. A data real e a contagem inferior permanecem
incertas; o determinante −18 não resolve as posições questionadas.

A [décima terceira rodada](docs/round13.md) testou a relação ID22/Kharos por
transposição colunar exata com qualquer ordem de 2–32 colunas. Nenhuma chave
ajusta o par; uma implementação independente confirma a contradição já na
primeira coluna. O método passou nos controles de pares conhecidos, mas isso
não identifica nenhum texto como plaintext nem exclui outras cifras.

A [décima segunda rodada](docs/round12.md) confirmou que Kharos e o livro ID22
têm exatamente o mesmo histograma de 137 dígitos, mas não os mesmos códigos
permutados: dois métodos independentes rejeitam essa conservação, mesmo
liberando as omissões de zeros. A enumeração verificou 54.740 padrões.
A sequência oficial Your True Colour foi acrescentada ao inventário, sem gloss.

A [décima primeira rodada](docs/round11.md) comparou dois formatos de cópia
com custos de endereços e comprimentos pagos e decodificação exata. O critério
distingue cortes/fronteiras em 119/120 alvos sintéticos pareados. Em Kharos,
referências a códigos custam 277 bits contra 286 de referências raw, mas
13 dígitos ficam literais. Isso não identifica a cifra ou produz inglês.

A [décima rodada](docs/round10.md) revisou fontes por modalidade e examinou um
texto externo de Kharos. Um parser de cópia recupera todos os positivos, mas
deixa 81/137 dígitos do alvo sem reconstrução no limiar principal. Uma cobertura
por 14 fragmentos raw não transfere automaticamente fronteiras dos códigos.
Não houve novo plaintext longo atestado nem saída inglesa para esse livro.

A [nona rodada](docs/round9.md) excluiu 18 famílias adicionais de estado e
comprimento para os zeros importados e auditou os metadados: `book_positions`
contém offsets de texto, apesar de ser descrito como posição física. Duas
transcrições da wiki coincidem com o corpus; uma gravação histórica exigiu
verificação humana e não forneceu quadros. A expansão de tabelas foi encerrada
até uma pista de serialização independente.

A [oitava rodada](docs/round8.md) verificou 15 famílias de regras de zeros
considerando todos os alinhamentos dos códigos importados. Treze têm
contradições forçadas; duas tabelas cabem no treino, mas não identificam as
decisões novas. Um ciclo fixo 4×4 de formatação também falha. A [posição no
plano](docs/plan_status.md) distingue sete frentes e quatro pendências principais.

A [sétima rodada](docs/round7.md) testa a recuperação de fronteiras/zeros a
partir dos dígitos brutos em duas versões e novos autores. O parser usa chave
correta fornecida; não é busca de chave nem tradução de 469. Há 480 condições
positivas e 960 controles de ordem pareados, com protocolos congelados e
diagnóstico exato das falhas. [Método](docs/raw_parser.md).

A [sexta rodada](docs/round6.md) revisou literalmente as 70 saídas V4, executou
600 avaliações externas de um critério lexical e auditou a segmentação dos
dígitos. Nenhuma candidata longa foi identificada; o avaliador não qualificou
e o controle modular ficou bloqueado no reservado. A reconstrução intermediária
ainda depende de códigos/zeros importados, sem regra raw→tokens validada.

A [quinta rodada](docs/round5.md) melhorou a busca em prosa cifrada copiada,
qualificou uma nova versão em90testes e executou297controles nos livros.
Há sinal de tetragramas nos três nulos testados, mas nenhuma saída validada
como inglês coerente. A origem desse sinal permanece em investigação.

A [quarta rodada](docs/round4.md) qualificou V2 em 180 testes de autores novos
e executou a busca homofônica nos livros com 297 controles reotimizados.
A saída não é inglês coerente; a vantagem não persistiu nos controles de
bigramas e blocos. Prosa cifrada copiada ainda revelou falhas do solucionador.

A [terceira rodada](docs/round3.md) executa o plano auditado: qualificação
homofônica em180ajustes, modelos gerativos, fontes e leitura matricial.
Nessa versão V1, o solucionador passou5de6cenários e o gate permaneceu fechado;
a quarta rodada usa protocolo novo e qualificação distinta.

A [segunda rodada](docs/round2.md) testa Hill módulo29, homofonia com nulos de
bigramas, o canal residual e a geometria do mapa.

A [auditoria do Deep Research](docs/research_crosswalk.md) corrige as pistas de
mapas e validação externa. O [plano original](docs/next_experiments.md) preserva as frentes P01–P07;
a [revisão atual](docs/mission_plan_v2.md) define as próximas decisões.

O [relatório da primeira rodada](docs/report.md) distingue resultados demonstrados, indícios e
hipóteses. [Protocolo de validação](docs/validation_protocol.md).

## Reproduzir

Python3.11+ e NumPy2.3.5; a terceira rodada também requer `g++` C++17.
Os testes de corpus/matrizes/estrutura usam stdlib.

```sh
python -m pip install -r requirements.txt
python scripts/bootstrap_sources.py
make experiments
make round2
make round3
make round4
make round5
make round6
make round7
make round8
make round9
make round10
make round11
make round12
make round13
make round14
make round15
make round16
make round17
make round18
make round24
make round25
make round26
make round31
make round32
make round33
make test
```

`make reproduce` também obtém as fontes fixadas por commit. Os scripts não
necessitam credenciais nem acesso ao jogo. A primeira obtenção das referências
públicas exige rede; os artefatos normalizados e resultados ficam versionados.
A bateria de criptoanálise usa uma referência externa inglesa de Alice, não
Tibia, com pontuador congelado. Resultados estocásticos usam sementes fixas.
Os números de tempo de execução dependem da máquina; reserve alguns minutos.
`make round15-full` repete também as 468 buscas completas dos controles da
rodada15; `make round15` confere os vencedores registrados e refaz os positivos
e as buscas observadas. O relatório explica o alcance de cada reprodução.

## Material

| Caminho | Conteúdo |
|---|---|
| `sources/manifest.json` | Três repositórios de origem, commits e hashes dos arquivos |
| `data/normalized_books.json` | Corpus original de dígitos + reconstrução de códigos e símbolos |
| `data/normalized_splits.json` | Divisões e máscaras de reutilização |
| `data/historical_sources/` | Metadados, URLs, respostas HTTP e hashes da pesquisa histórica |
| `scripts/` | Auditoria, reconstrução, cifras, geradores e controles |
| `tests/` | Controles positivos e verificações automatizadas |
| `results/` | Saídas JSON e logs reais das execuções |
| `docs/hypotheses.json` | Registro de hipóteses, resultados negativos e limites |
| `docs/` | Relatórios especializados e síntese |

Clones upstream completos e capturas HTML/TXT ficam na cópia local, ignorados
pelo Git; fontes podem ser recuperadas dos commits e URLs registrados. A ausência
de XLSX materializado via Git LFS é explicitada na auditoria; usamos JSON/CSV
versionados, não fingimos ter reexecutado a planilha operacional.

Código original sob MIT. Texto de Tibia ©CipSoft GmbH; dados, mapas e pesquisas
upstream preservam atribuição e termos próprios. Projeto independente, sem
vínculo com CipSoft. Consulte [atribuições](docs/attribution.md).

# Comparação: corpus 469 × quest Bonelord Language

**Data:** 13/12/2026 · **Corpus:** 70 livros de Hellgate, 11.263 dígitos (`data/normalized_books.json` em felipekelemen/469-tibia-investigation) · **Quest:** tarefa "Bonelord Language" da quest *20 Years a Cook*

## Veredito geral

**Não há contexto de quest legível ligando as três âncoras ao corpus.** A tarefa é uma piada narrativa: o segredo da linguagem é prometido e nunca revelado — o professor morre no instante em que vai contar. Nenhuma âncora (Quirefang, Professor Rudebert Evul, limite de 540 segundos) produz match real no corpus; os números que aparecem são ruído esperado, e o número mais chamativo, 540, nem sequer ocorre nos livros. Isso não afirma tradução nem ausência de mensagem na montagem dos fragmentos — só que esta quest não fornece chave, texto-âncora nem restrição útil para a investigação.

## O que a quest realmente diz

Na tarefa "Bonelord Language" de *20 Years a Cook*, Draccoon pagou caro a um cientista maluco para quebrar o código da linguagem dos bonelords. O jogador viaja a Quirefang, usa a Ominous Trashcan, encontra o Professor Rudebert Evul e limpa três andares do porão dele (Cellar Rats; Adventurers Banes, caixas com reflexão de dano alta; Adventurers Nemesis, barris) dentro do limite de 540 segundos (9 minutos). Ao voltar à superfície, quando o professor está prestes a revelar o segredo, Fryclops cai do céu sobre ele, matando os dois. Reporta-se a Draccoon. Nenhum dígito, nenhuma palavra em 469, nenhuma chave é entregue em nenhum ponto [1].

Contexto de design: os limites de tempo são o padrão mecânico da quest inteira — outras tarefas têm teto de 600 segundos (Ghost Hunt, Revenge Best Served Fried!, Charged Machine, Pirate Ship) e uma tem 200 segundos + extensões [1]. Os 540 segundos são um timer de tarefa entre vários, não um número plantado como pista. Todas as tarefas têm cooldown de 20 horas [1].

## Âncora 1 — Quirefang

- **Na quest:** apenas o local onde fica a Ominous Trashcan que leva ao professor [1]. Quirefang é a ilha de Gray Beach/The Hive, implementada no Winter Update 2011 [2] — conteúdo muito posterior aos livros de Hellgate e sem relação temática com bonelords (é território de insetoides e deeplings).
- **Checado no corpus/repo:** busca textual no repo por "Quirefang" — 0 resultados. Derivações numéricas ad hoc: "QUIREFANG" tem 9 letras; soma A1Z26 = 98, que ocorre 19 vezes no corpus como substring — frequência comum para um par de dígitos qualquer neste corpus (pares variam de 13 a mais de 150 ocorrências), sem regra pré-declarada que ligue soma de letras a posição ou significado. Sem regra, isso é ruído por construção: qualquer nome gera algum número que ocorre.
- **Veredito:** sem match. Local de quest reutilizado, sem ponte para Hellgate.

## Âncora 2 — Professor Rudebert Evul

- **Na quest:** o "cientista maluco" contratado para quebrar o código; morre antes de revelar qualquer coisa [1]. O nome é trocadilho ("Evul" ≈ evil), no tom cômico da quest de aniversário. Ele não fala 469, não cita livros, não deixa notas.
- **Checado no corpus/repo:** busca textual no repo por "Rudebert", "Evul", "Draccoon" e "Fryclops" — 0 resultados em todos. Derivações ad hoc: "RUDEBERT" soma A1Z26 = 93 (17 ocorrências), "EVUL" = 60 (94 ocorrências), "PROFESSOR" = 131 (0 ocorrências) — espalhamento típico de substrings curtas num corpus estruturado, sem padrão que sobreviva a qualquer controle. Nenhuma rodada anterior (R1–R50, proveniência, auditoria da calculadora) encontrou referência a esse personagem ou a qualquer cientista que tivesse decifrado a linguagem.
- **Veredito:** sem match. O personagem existe para *não* entregar o segredo; tratá-lo como fonte seria inverter a piada.

## Âncora 3 — Limite de 540 segundos

- **Na quest:** teto de duração da tarefa, 9 minutos para limpar três andares [1]. Como mostrado acima, timers de 600/540/200 segundos são a mecânica padrão da quest.
- **Checado no corpus:** contagem direta nos 70 livros (11.263 dígitos, substrings sobrepostas, sem cruzar fronteira de livro):
  - `540`: **0 ocorrências, em 0 livros.** Sob dígitos iid uniformes esperar-se-ia ~11,1 — mas o corpus não é iid: só 519 dos 1.000 trigramas possíveis ocorrem; 481 trigramas têm contagem zero, então a ausência de um trigrama específico não é, sozinha, um sinal. É consistente com a fonte calculadora auditada em 12/12: `54` é um dos 20 pares proibidos das quatro telas de 33 dígitos, e nos gaps pós-máscara pares proibidos aparecem a 7,52% (233/3.099), bem abaixo de qualquer baseline de material estranho. O par `54` em si ocorre 48 vezes no corpus bruto (cola/edição), mas nunca seguido de `0`.
  - Para contraste, números com lastro real no corpus: `3478` ocorre 24 vezes em 24 livros (esperado iid ~1,1) e `469` ocorre 1 vez. Ou seja: quando um número é estrutural, ele aparece muito; 540 não aparece nada.
  - Comprimentos de livro: mínimo 35, mediana 143, máximo 294 dígitos — nenhum livro tem 540 dígitos, e nenhum padrão de comprimento perto de 9/540 se destaca.
- **Veredito:** sem match — e o sinal é negativo. Se 540 fosse uma pista plantada para os livros, seria de se esperar presença anômala; há ausência total, explicável pela fonte calculadora.

## O que é match real, o que é ruído

| Alegação | Evidência | Classificação |
|---|---|---|
| A quest promete e não entrega o segredo da linguagem | Professor morre ao revelar; nenhum dígito/chave na tarefa [1] | Fato de quest — contexto útil apenas como "a CipSoft brinca com o mistério, não o resolve aqui" |
| 540 ausente do corpus | 0/11.263 dígitos; 481/1.000 trigramas também ausentes; `54` é par proibido das telas | Ruído/ausência esperada — não é pista |
| Somas A1Z26 dos nomes ocorrem no corpus | 98→19×, 93→17×, 60→94×, 131→0× | Ruído — sem regra pré-declarada, qualquer nome "acerta" |
| Quirefang/Rudebert/Draccoon/Fryclops no repo | 0 resultados textuais | Ausência — nenhuma ponte documental |
| Livros escritos em 469, "mathemagic", calcular em segundos | Fala do Wrinkled Bonelord em Hellgate [3] | Contexto de lore real, mas anterior e independente desta quest; já incorporado à investigação |

## Conclusão para a investigação

Esta quest não adiciona restrição, texto-âncora nem chave. O único valor dela é negativo e de proveniência: confirma que, pelo menos até *20 Years a Cook*, a CipSoft tratava o segredo da 469 como piada recorrente — promessa sem entrega — o que é compatível tanto com "não há mensagem" quanto com "a mensagem, se existe, não seria revelada numa tarefa cômica". A pergunta aberta continua sendo a montagem dos fragmentos da fonte calculadora, com qualificação em mensagens plantadas antes de qualquer score — não esta quest.

## Fontes

1. TibiaWiki (Fandom), "20 Years a Cook Quest/Spoiler", seção Bonelord Language — https://tibia.fandom.com/wiki/20_Years_a_Cook_Quest/Spoiler (acessado 13/12/2026)
2. TibiaWiki (Fandom), "Gray Beach" — https://tibia.fandom.com/wiki/Gray_Beach (Quirefang, Winter Update 2011)
3. TibiaWiki (Fandom), "A Wrinkled Bonelord" — https://tibia.fandom.com/wiki/A_Wrinkled_Bonelord (transcrição: livros em 469, mathemagic)
4. Corpus e auditoria: felipekelemen/469-tibia-investigation, `data/normalized_books.json` (70 livros, 11.263 dígitos) e `docs/calculator_source_20261212.md` (quatro telas de 33 dígitos, 64,91% de cobertura com peças ≥4). Contagens de substring feitas diretamente sobre o corpus para este pack; nenhum código do repo foi executado.

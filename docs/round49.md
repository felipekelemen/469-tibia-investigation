# Rodada 49 — espaço final opcional e chave compartilhada

Fechamento em 4 de dezembro de 2026. Base publicada:
`5e9644aac011578ec4e2bf66702c8a995f089dc5`. A rodada já estava iniciada quando
chegaram as críticas externas; concluímos sua verificação sem abrir outro ataque.

**Nenhuma tradução validada. Uma tabela compartilhada Chayenne/Knightmare é
incompatível com a família e o léxico fixados, mesmo admitindo um espaço final.**
Encerramos a prioridade desta linha. O [plano v5](mission_plan_v5.md) passa a
priorizar auditoria de informação e restrições externas antes de outro decifrador.

## Hipótese e escopo

A R48 proibia espaços nas bordas. Suas cinco estruturas possíveis para
Chayenne faziam Knightmare terminar em espaço. A extensão pré-fixada permite
zero ou um espaço codificado final por fragmento, preservando-o no texto de
fio (`wire_text_frames`) e na recodificação exata. Continua proibindo espaço
inicial, repetido, mensagem vazia e prefixo pendente.

Mesmo modelo: 26 letras, espaço, uma célula não usada; 45 pares de prefixos
vezes 28 escolhas de espaço = 1.260 estruturas. Mapa injetivo, direção normal,
estado inicial novo em cada fragmento, léxico CMU de 122.368 formas, busca
lexical e bigramas da R44. Todos os dígitos/zeros preservados, sem mapa
intermediário importado. Chayenne tem dois fragmentos; Knightmare concatena
seus sete grupos num fragmento. Três ajustes por par: individuais e conjunto
com a mesma chave. O conjunto é resolvido integralmente no CSP, não por
interseção das cinco melhores saídas salvas.

Limites por ajuste: 100.000 nós, 1.000 soluções; os limites não são UNSAT nem
unicidade. Escolhas indistinguíveis de espaço não observado são agrupadas;
transferência mantém `?` em células não vistas. O ajuste conjunto usa os dois
textos e não é validação semântica independente deles. Avar não é atacado nesta
rodada: seu negativo R48 não é estendido à política de espaço final.

[Protocolo](../data/round49_protocol.json),
[20 pares conhecidos](../data/round49_fixtures.json),
[57 pares nulos](../data/round49_null_inputs.json) e
[64 insumos congelados](../data/round49_execution_manifest.json) antecedem os ajustes.
A terceira família nula, que preserva o último dígito de cada fragmento, também
foi fixada antes dos ajustes. Resultados em JSON compacto, sem alterar conteúdo.

## Recuperação em mensagens conhecidas

Janelas naturais de Silas Marner/North and South, fora do treino do pontuador,
sem sobreposição de posições com R46–48 ou entre as janelas R49. Cada par
contém dois trechos distintos da mesma obra sob uma chave compartilhada. São
20 pares, não 60 fontes independentes. Os comprimentos decimais igualam os
reais, inclusive o grupo isolado `0` de Knightmare; as demais repetições e
frequências não são todas igualadas. Grupos sintéticos podem começar em zero.
Oito padrões de espaço final são distribuídos por regra determinística.

| Desenho, 10 pares cada | Chayenne individual exata | Knightmare individual exata | Ambos individuais exatos | Ambos conjuntos exatos | Conjunto único e completo |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tabela uniforme | 4 | 1 | 1 | 7 | 1 |
| Caracteres frequentes em células curtas | 3 | 1 | 0 | 7 | 0 |

Seis ajustes conjuntos por desenho têm algum limite. A verdade aparece no
conjunto encontrado em 7/10 e 8/10, respectivamente. O resultado mostra valor
das restrições compartilhadas **nesses pares conhecidos**, sem qualificar um
tradutor geral nem provar impossibilidade em 24 dígitos. A comparação conjunto/
individual é pareada aqui; comparações com R48 usam outras janelas e regras.

## Resultados reais

| Ajuste | Textos distintos encontrados | Ajustes limitados | Resultado |
| --- | ---: | ---: | --- |
| Chayenne | 1.323 | 1 | Ambíguo/incompleto |
| Knightmare | 11.339 | 10 | Ambíguo/incompleto |
| Chave compartilhada | 0 | 0 | Incompatível nesta família/léxico |

Os textos e vencedores individuais continuam os mesmos da R48. Chayenne:
`HE I WEB SHE WYBLE US NOBORU / SSN OU UY BE`. Knightmare: `SHE DAELIM TO ASK`.
Não são traduções, não corrigimos nomes nem completamos frases. Contagens em
buscas limitadas são limites inferiores, não enumerações exaustivas.

Todas as 1.260 escolhas conjuntas são excluídas. Agrupamento produz 134 registros
de rejeição estrutural e **362 ajustes lexicais**, todos com ao menos uma palavra
sem correspondente no léxico. Um parser por estados e comparação independente
com o dicionário confirmam esses certificados. Isso não exclui outro vocabulário,
outra língua, outros enquadramentos ou toda hipótese de sistema compartilhado.

## Controles e significado dos escores

57 pares nulos, 19 por família; 114 mensagens componentes, 171 ajustes. Cada
par passa pelos mesmos três modos de busca. Não contar modos como amostras novas.

| Nulo | Chayenne com testemunha | Knightmare com testemunha | Conjunto com testemunha | Escores Knightmare ≥ real |
| --- | ---: | ---: | ---: | ---: |
| Embaralhamento por grupo | 3/19 | 19/19 | 0/19 | 16/19 |
| Dígitos uniformes | 2/19 | 19/19 | 0/19 | 12/19 |
| Embaralhamento preservando dígito final | 2/19 | 19/19 | 0/19 | 17/19 |

Nenhum dos 19 controles de cada família supera/iguala o escore de Chayenne;
cauda com correção +1 = 0,05 em cada família. A saída continua incoerente e as
famílias não são confirmações semânticas independentes. Para Knightmare as
caudas são 0,85/0,65/0,90. São caudas do **melhor escore encontrado**, não
probabilidades de tradução correta; todos os 57 controles Knightmare e dois
embaralhados Chayenne têm limites. Nenhum conjunto nulo tem testemunha ou
limite: a mesma ausência de solução no real não demonstra origem sem texto.

## Verificação e decisão

80.414 chamadas lexicais: 19.506 nos positivos, 1.142 nos alvos e 59.766 nos
nulos. 294.840 escolhas estruturais em 234 ajustes. Certificados independentes
dos alvos: todos confirmados; 52 verificações por DFS com outra implementação
nos individuais, demais por estrutura/domínio vazio/testemunha direta.
São implementações distintas na mesma infraestrutura, não revisão externa.

```sh
make round49       # hashes, regeneração, chaves, certificados e agregações
make round49-full  # repete também todas as buscas
make test
```

A reprodução completa em cópia limpa confirmou resultados idênticos; **416 testes
passaram**. O registro e os testes acompanham esta publicação
em `results/round49_clean_replay.json` e `results/round49_replay/`.
Os arquivos experimentais recusam sobrescrita. Nenhum parâmetro científico
foi alterado depois do congelamento.

**Decisão:** não abrir outra variante de espaços/prefixos. Manter a missão de
tradução local, com retorno condicionado a restrição nova ou ganho demonstrado
de capacidade. A próxima etapa é a auditoria delimitada do plano v5.

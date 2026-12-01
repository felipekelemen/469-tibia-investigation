# Plano v4 — descobrir leituras locais de alta confiança

Esta revisão atende à mudança de escopo solicitada após a R43. Substitui o
plano v3 como orientação atual; protocolos, falhas e conclusões anteriores
continuam preservados. Não exige tradução oficial prévia, nem um tradutor
universal para aceitar uma descoberta restrita a uma mensagem.

## Objetivo e evidência

Descobrir a regra e o sentido de Avar Tar, Knightmare, Chayenne ou passagens
importantes dos livros. Uma hipótese própria pode ser atacada imediatamente
quando especifica operações reproduzíveis e gera restrições verificáveis.
A pesquisa documental apoia esses ataques; não é requisito para começá-los.

Uma leitura ganha confiança quando: usa uma regra compartilhada sem exceções
inventadas para cada palavra; explica o trecho inteiro; há poucas alternativas
comparáveis; o procedimento consegue recuperar mensagens conhecidas de tamanho
e estrutura semelhantes; sequências de controle não produzem resultados tão
bons; e restrições adicionais, não usadas para escolher a leitura, a confirmam.
O contexto da lore ajuda a avaliar uma candidata, mas não transforma uma frase
inventada ou fornecida ao solucionador em tradução descoberta.

Uma demonstração matemática de impossibilidade vale para uma família definida.
A conclusão de que os números originais foram criados sem texto exigiria
evidência sobre sua produção. Ausência de solução continua sendo um resultado
possível: não será convertida artificialmente em ausência de significado.

## Sequência priorizada

1. **Inteiros como palavras e alfabeto desconhecido — R44.** Ampliar o ataque
   afim da R28 para qualquer permutação das 26 letras, com palavras e chave
   descobertas conjuntamente. Avar Tar oferece 20 grupos com repetição;
   Knightmare é curto e permite medir ambiguidade. Bases 26 canônica e bijetiva,
   nas duas direções, com limites e controles fixados antes das saídas reais.
   Essa extensão de chave é mais ampla; a fronteira de uma palavra por grupo é
   uma suposição mais restrita que a segmentação interna permitida na R28.
2. **Relaxar a fronteira que de fato falhar.** Se a hipótese anterior for
   incompatível, testar grupos como blocos que podem conter mais de uma palavra,
   com um alfabeto compartilhado e segmentação inferida. Essa família também
   pode atacar as sequências contínuas de Chayenne. Antes do corpus real,
   medir poder de recuperação em mensagens igualmente curtas, sem fornecer o
   inglês de destino. Não confundir milhares de segmentações com evidência.
3. **Mecanismo conjunto para trechos reutilizados.** Se as representações de
   inteiro falharem, priorizar um modelo compacto de emissão variável por
   letra/sílaba ou por estado, usando fronteiras e repetições como restrições.
   Distinguir esse modelo dos mapas fixos já examinados nas R20–23/33–38.
   Congelar a regra em um trecho, transferir para outro e contabilizar as cópias
   entre livros e Chayenne. Só investir em otimização extensa após demonstrar
   recuperação em positivos comparáveis.
4. **Confrontar cada candidata com alternativas.** Publicar o texto literal,
   a chave e todos os passos; registrar palavras indecididas e mudanças de
   regra. Comparar contra controles e outras frases possíveis. Uma leitura
   estável de um trecho é uma entrega válida, mesmo sem decifrar o restante.
5. **Consolidar conclusão por trecho.** Classificar como leitura de alta
   confiança, candidata ambígua, incompatibilidade dentro de uma família ou
   inconclusivo. Não exigir uma conclusão comum para mensagens que podem ter
   mecanismos distintos. Registrar o que mudaria cada avaliação.

3478, BEHOLDER, BONELORD e Hellgate podem fornecer restrições aos ataques,
mas não serão impostos como traduções conhecidas. Novos mecanismos matriciais
precisam acrescentar uma operação concreta não refutada nos testes anteriores;
rotacionar tabelas sem previsão verificável não basta. O `4378` de Avar Tar
permanece literal e não é corrigido para `3478`.

Todos os textos reais já foram examinados. Uma divisão nova pode testar
consistência e transferência de chave, mas não recria um conjunto semanticamente
cego. Os controles sintéticos desta fase usam fontes separadas do treinamento
do pontuador e preservam seus limites de representatividade.

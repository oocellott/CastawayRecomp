# Castaway Recomp 0.1.5

Esta versão reúne novas revisões locais de PT-BR e registros de validação visual da primeira e da segunda ilhas. Ela não declara a tradução completa da campanha.

## Áreas conferidas

- Na Praia Oeste da Ilha do Avião, a viagem pelo mapa foi repetida com uma execução limpa usando o pacote atual. A interação com um coqueiro mostrou “Pegar Folhas de Palmeira”, “Pegar Cocos” e “Coqueiro”. O painel foi comparado em 1×, 2× e 3×.
- Na Selva do Rio Sul, a chegada pela Passagem do Cânion foi reproduzida. Uma rota oeste prolongada chegou a uma clareira junto a uma elevação. Ali, “Grama” e “Colher grama” e o rótulo “Árvore Desconhecida” apareceram com o pacote atual. O painel da grama foi comparado em 1×, 2× e 3×. O mapa dessa área mostra a Ilha do Avião e permite alternar para a Ilha do Naufrágio.
- Na Selva do Avião, foram observados itens e ações revisados, incluindo árvore de ti, folhas de ti, pepinos, cipós e plantas coletáveis. A passagem da Caverna Escura para a Selva da Rocha do Crânio também foi validada em rodadas anteriores.
- As Planícies do Rio Oeste e do Rio Leste, a passagem do cânion, o trigo e a planta desconhecida permanecem cobertos pelos registros anteriores. Os limites de captura de itens estão discriminados em [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv) e [VALIDACAO-ITENS.md](VALIDACAO-ITENS.md).

## Praia Leste e textos antigos em estados rápidos

A rota da Praia Leste foi reproduzida com o pacote atual numa execução limpa. A captura `praia-leste-rota-atual-237` mostra “Flor de Hibisco Amarela” durante o percurso. Essa observação substitui a lacuna anterior sobre não haver uma rota atual carregada. Uma captura antiga da costa exibe “Pegar Relva”, mas veio de um estado rápido anterior e não reflete a tabela atual: a tabela usa “Colher grama”, vista na Selva do Rio Sul.

A revisão local posterior corrigiu a atribuição da captura 237. A flor fica na trilha percorrida a partir da Praia Oeste, antes da entrada da Selva do Avião. Veja [TRADUCAO.md](TRADUCAO.md) para a evidência atual da rota.

A checagem do mapa depois de atravessar o cânion também corrigiu a atribuição da clareira. O mapa mostrou as Planícies do Rio Oeste como local atual. As capturas antigas da grama e da árvore pertencem às Planícies do Rio Oeste.

## Texturas e limites

As comparações anteriores em 1×, 2× e 3× estão descritas em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md). Nesta rodada, os painéis do coqueiro e da grama foram comparados nas três escalas e não mostraram as linhas soltas já corrigidas. Isso não substitui uma comparação de escala para cada painel da ilha.

A tabela de recursos da Leste contém 173 registros. A captura atual confirma o nome da flor de hibisco amarela, cujos dois IDs aparecem como duplicatas; 147 registros continuam revisados apenas na tabela, sem texto associado a uma captura. Por isso, esta versão registra o progresso da segunda ilha sem marcar a validação visual completa.

## Versão e artefatos

O launcher e o instalador desta release usam a versão 0.1.5. A ISO, os saves, os estados rápidos e o jogo compilado não fazem parte da release. Cada pessoa fornece sua própria ISO compatível.

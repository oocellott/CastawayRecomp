# Correção visual de interfaces

As linhas em ângulo reto foram reproduzidas em bordas de painéis de interface ao renderizar acima da escala nativa. O ajuste do shader usa a cobertura de pixels nativa em peças planas indexadas próximas à interface e recupera a interpolação no interior das peças.

## Verificação

- Comparação visual do mesmo menu antes e depois em 2×, com desaparecimento da linha observada no recorte testado.
- Verificação visual em 1×, 2× e 3×, incluindo formatos 4:3 e 16:9 nos casos testados.
- Cenas curtas de praia e ocupação verificadas em 2× e 3×.
- Teste de idempotência do ajuste e preparação completa em instalação isolada concluídos.

## Diálogo de salvamento

Nesta rodada, o teste abriu Salvar/Sair, escolheu Salvar e o cartão 1 em um cartão descartável. O diálogo “Salvar o jogo no cartão de memória 1?” foi inspecionado em 1×, 2× e 3× com tela larga. Nos recortes examinados, as linhas em ângulo reto das imagens originais não ficaram visíveis.

O teste usou um estado local já carregado e o runtime com a correção integrada. As novas redações do tutorial foram verificadas automaticamente. Outros painéis, equipamentos e configurações ainda exigem conferência visual durante a campanha.

O instalador mantém a versão 0.1.3. Para aplicar a correção em uma instalação existente, feche o jogo e o launcher e execute o instalador atualizado para reparar a instalação. O launcher solicita nova preparação quando detecta ajustes anteriores. A ISO e os saves são preservados. A busca de atualizações não detecta alterações dentro da mesma versão.

## Caverna e selva da segunda ilha

Foram capturadas telas em 1×, 2× e 3× com tela larga para quatro situações. A passagem íngreme, a identificação de uma árvore na selva, o aviso de energia insuficiente e o título das Planícies do Rio Oeste foram comparados visualmente. Nos recortes examinados não apareceram as linhas soltas em ângulo reto relatadas anteriormente.

A comparação cobre apenas essas telas. Capturas posteriores registram trechos de outras regiões, inclusive a Leste, mas a inspeção integral de todos os painéis e texturas da segunda ilha continua pendente. Não houve alteração no shader nesta rodada.

## Nova comparação local

A passagem, a identificação de árvore e o texto “Planícies do Rio Oeste” foram comparados em 1×, 2× e 3× com tela larga. Os recortes examinados não mostraram as linhas soltas. O texto da localização apareceu na selva. Uma rodada posterior confirmou a entrada na planície Oeste. A área leste continua sem captura visual confirmada. O shader permaneceu inalterado.

## Planícies do Rio Oeste

A descoberta das planícies, a notificação do novo livro e a ação de colher pêssegos foram comparadas em 1×, 2× e 3× com tela larga. Nos painéis e rótulos examinados não foram observadas as linhas soltas em ângulo reto. O shader permaneceu inalterado.

As capturas locais estão em `work/texturas-041/`. A borda da garganta foi examinada durante a busca inicial pela passagem. Naquele ponto, a travessia para a Leste e a comparação de suas texturas ainda estavam pendentes. A seção específica da Leste registra as verificações posteriores.

### Busca da passagem para a Leste

A varredura adicional do mapa não revelou um destino selecionável com o nome da Leste no estado testado. O guia indica a Passagem do cânion ou uma ponte de corda junto ao abismo como formas de acesso. Ainda falta capturar a Leste e comparar seus painéis em 1×, 2× e 3×. O shader não foi alterado nesta rodada.

### Repetição com a tradução atual

As telas de descoberta, novo livro e coleta de pêssegos na Oeste foram renderizadas em 1×, 2× e 3× com tela larga usando a tabela PT-BR atual. Nos recortes examinados não foram vistas linhas soltas em ângulo reto. As capturas estão em `work/texturas-planicies-053/`. Naquele ponto, a Leste ainda não tinha verificação visual. A seção específica abaixo contém as capturas posteriores.

### Revisão dos recursos da Leste

Foram padronizados os nomes da laranja-sanguínea, da laranjeira-sanguínea e da pimenta. A coleta de pimentas já usava o termo adotado. Os testes conferiram a tabela completa e os nomes alterados.

Com a tabela atual, a interação com um pessegueiro na Oeste foi renderizada em 1×, 2× e 3×. Os três recortes examinados não mostram as linhas soltas relatadas. As capturas estão em `work/texturas-revisao-058/`. Naquele ponto, a Leste seguia sem captura confirmada. As capturas posteriores aparecem na seção específica abaixo. Nenhum shader foi alterado.

### Planícies do Rio Leste

A entrada pela passagem do cânion foi confirmada no mapa. Um save de teste foi gravado em cartão descartável e recarregado pelo menu para conferir os textos atuais. A exploração mostrou a passagem, as ações de coleta de algodão e trigo e o rótulo de identificação de planta desconhecida. O mapa confirmou depois que a Passagem do cânion conecta as duas planícies.

Os rótulos da passagem foram comparados em 1×, 2× e 3× com tela larga em `work/texturas-passagem-155/`. Os de planta desconhecida e trigo foram comparados nas mesmas escalas em `work/texturas-leste-151/`. Nos recortes examinados não apareceram as linhas soltas dos relatos anteriores. O shader permaneceu inalterado.

A revisão textual dos nomes relacionados está em [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv). Os registros com texto coincidente em captura indicam correspondência de redação, pois a tela não revela o ID da string. Os demais foram conferidos apenas na tabela. A cobertura visual de todos os recursos, diálogos e condições da região ainda não está comprovada.

### Praia Oeste na versão 0.1.5

Após viajar para a Praia Oeste numa execução nova com o pacote atual, o painel de um coqueiro exibiu “Pegar Folhas de Palmeira”, “Pegar Cocos” e “Coqueiro”. Foi comparado em 1×, 2× e 3×. As bordas do painel e o texto permaneceram íntegros nos recortes observados. Esta verificação cobre esse painel e não todos os itens da praia.

### Clareira das Planícies do Rio Oeste na versão 0.1.5

Na clareira a oeste da chegada, a interação com a grama mostrou “Colher grama” e “Grama”. O painel foi comparado em 1×, 2× e 3× sem as falhas de borda anteriores. “Árvore Desconhecida” também apareceu no percurso. Os recortes cobrem esses rótulos, não todos os recursos da selva.


A rodada mais recente repetiu a viagem às Planícies do Rio Leste pelo mapa da Ilha do Avião, varreu oito direções e percorreu caminhos cardeais mais longos. Os caminhos ao norte, oeste e leste não revelaram outros painéis. Ao sul, a passagem do cânion permaneceu acessível. O arbusto de algodão apareceu em outro ponto do percurso. A comparação 1×, 2× e 3× de “Planta Desconhecida” e “Pé de Trigo” segue limpa. O rótulo “Planícies do Rio Leste” foi conferido na seleção do mapa. As evidências locais ficam em `work/ilha2-024/leste-final-8dir-217-*`, `work/ilha2-024/leste-rota-longa-218-e`, `work/ilha2-024/leste-rota-longa-219-*`, `work/ilha2-024/leste-fresh-viajar-216` e `work/texturas-leste-151/`.

### Trilha da Praia Oeste

As capturas das rodadas 266 e 267 mostraram o painel da flor amarela em 1×, 2× e 3×. Os recortes mantêm o texto legível e sem as linhas em ângulo reto já corrigidas. A revisão da rota confirmou o trajeto a partir da Praia Oeste. O objetivo de encontrar a outra praia permanecia em aberto.

O pacote atual também foi usado nos painéis de planta desconhecida, trigo e algodão na Leste e de grama e árvore desconhecida nas Planícies do Rio Oeste. Nas escalas verificadas, os textos estão legíveis e os recortes não mostram as falhas anteriores. Nenhum ajuste no shader foi necessário.

### Nova comparação dos painéis da segunda ilha

O diálogo do cartão de memória foi comparado em tela larga a 1×, 2× e 3×, mais uma captura em 4:3 a 2×. Foram examinados os cantos da faixa de texto e da moldura externa, onde apareciam as linhas soltas em ângulo reto. O defeito anterior ficou ausente nesses recortes.

O Manual de sobrevivência 2, a flor de hibisco amarelo, a Passagem do cânion, o pessegueiro e o pé de milho foram comparados em tela larga nas três escalas. As redações do manual cabem na lista de objetivos e os painéis examinados mantêm as bordas contínuas. As execuções usam o pacote da revisão local. Para o manual e a flor, a partida foi aberta pelo cartão para carregar as redações novas. As capturas e os recortes na resolução original ficam em `work/ilha2-visual-269/`.

### Praia Leste em 1×, 2× e 3×

Com o pacote PT-BR da revisão local, foram comparados em tela larga o aviso “Você explorou a segunda ilha!”, a notificação de encontro da praia, os painéis de toranjeira, mamoeiro, pedra, canteiro de melancias e cipós, e a inspeção do píer antigo com o aviso e a ficha da canoa. Também foram comparados a saída da Selva do Rio Sul e os painéis de identificação e coleta de arroz perto da trilha. Os rótulos estão legíveis e as linhas em ângulo reto do defeito anterior ficaram ausentes nos cantos examinados. Os quadros inteiros e os recortes em resolução original ficam em `work/ilha2-saida-270/`.

### Inventário de recursos em 1×, 2× e 3×

Uma sessão localizada percorreu os recursos da partida de teste e capturou 41 quadros em cada escala. “Hibisco Laranja” e “Hibisco Branco” foram vistos no inventário nas três escalas. Os nomes e as descrições cabem no painel, e as bordas examinadas permanecem contínuas. As capturas ficam em `work/ilha2-val-109/inventario-recursos-1x/`, `inventario-recursos-2x/` e `inventario-recursos-3x/`.

### Praia: rótulo Coco em 1×, 2× e 3×

Uma nova sessão percorreu 11.910 quadros por escala e capturou oito pontos do percurso da Praia. O rótulo isolado “Coco” aparece nítido nas três escalas; o painel mantém o contorno contínuo. Isso confirma os IDs repetidos `0:2308`, `0:4002`, `0:4004`, `0:4007` e `0:4025`. As capturas principais estão em `work/ilha2-val-109/coco-label-1x/frame_10450.png`, `coco-label-2x/frame_10450.png` e `coco-label-3x/frame_10450.png`.

### Selva: Flor de Hibisco Laranja

As capturas `work/ilha2-saida-270/selva-planta-1x/frame_14505.png`, `selva-planta-2x/frame_14505.png` e `selva-planta-3x/frame_14505.png` mostram “Flor de Hibisco Laranja” e a ação “Pegar Hibisco”. Texto e painel permanecem legíveis, sem corte ou quebra de borda. Os IDs `0:4524` e `0:4527` foram confirmados.

### Canteiro de Abacaxis em 1×, 2× e 3×

Uma nova reprodução chegou a 25.200 quadros em cada escala e guardou quatro pontos de captura. O painel mostra “Pegar Abacaxis” e “Canteiro de Abacaxis”; as duas redações estão legíveis e as bordas permanecem contínuas. Os IDs `0:4667`, `0:4670` e `0:6887` foram confirmados. Capturas: `work/ilha2-val-109/pineapple-1x/frame_25080.png`, `pineapple-2x/frame_25080.png` e `pineapple-3x/frame_25080.png`.

### Varredura de capturas históricas

O OCR local percorreu 7.632 imagens de sessões anteriores e novas; 7.631 foram lidas e uma imagem grande demais para o OCR foi ignorada. A busca ajudou a localizar ocorrências de “Algodão”, “Abacaxi”, “Limão” e “Hieróglifo”, mas elas aparecem em frases ou no plural. Esses registros ficaram como evidência parcial, sem contarem como validação do nome isolado.

Também testei a interação com o Coco em três sessões de 11.910 quadros, usando cópias de cartão. A seleção fez o Sim se deslocar, mas não abriu uma legenda visível “Pegar Coco”; por isso os IDs separados da ação de coleta continuam parciais. O painel “Coco” observado antes da interação valida apenas os IDs do nome do recurso.

Esta rodada confirmou dez IDs adicionais. A planilha da Leste agora tem 80 registros associados a evidência visual e 97 ainda marcados apenas como revisão textual; a inspeção visual completa continua pendente para estes últimos.

### Terceira ilha — revisão textual, comparação visual pendente

Foi preparada a planilha [VALIDACAO-TERCEIRA-ILHA.csv](VALIDACAO-TERCEIRA-ILHA.csv), agora com 152 registros de áreas, objetivos, diário, itens, descrições e notificações. A auditoria textual não marcou nenhum texto como visualmente confirmado. Dezoito entradas TEMP têm tradução disponível, mas a presença delas no jogo ainda é desconhecida. Os saves e estados locais disponíveis não levaram à terceira ilha; por isso, ainda não há evidência de painéis dessa ilha nem comparação de bordas em 1×, 2× ou 3×. Os defeitos de linhas soltas e cantos relatados anteriormente precisam ser conferidos depois que houver acesso à ilha.

### Céu noturno — triagem da captura enviada

A captura enviada mostra o jogo em 3× com o contador em 30 FPS. O céu tem manchas roxas irregulares e uma faixa horizontal junto ao horizonte; uma imagem isolada não mostra se isso é a textura noturna prevista pelo jogo ou uma falha de amostragem. O trecho de shader que já corrige bordas de painéis é condicionado a peças planas da interface; não encontrei uma correção específica de céu no runtime.

Tentei abrir uma cópia do cartão de memória numa execução local para comparar a mesma cena. O processo terminou durante a inicialização gráfica, antes de gerar um quadro, e o cartão original não foi alterado. Não mudei o shader nem a configuração de vídeo com essa evidência. A causa continua sem confirmação; a comparação útil é a mesma posição e horário em 1×, 2× e 3×, usando o perfil D3D12 atual.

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

A entrada pela passagem do cânion foi confirmada no mapa. Um save de teste foi gravado em cartão descartável e recarregado pelo menu para conferir os textos atuais. A exploração mostrou a passagem, as ações de coleta de algodão e trigo e o rótulo de identificação de planta desconhecida. A saída para a Selva do Rio Sul também foi alcançada.

Os rótulos da passagem foram comparados em 1×, 2× e 3× com tela larga em `work/texturas-passagem-155/`. Os de planta desconhecida e trigo foram comparados nas mesmas escalas em `work/texturas-leste-151/`. Nos recortes examinados não apareceram as linhas soltas dos relatos anteriores. O shader permaneceu inalterado.

A revisão textual dos nomes relacionados está em [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv). Os registros com texto coincidente em captura indicam correspondência de redação, pois a tela não revela o ID da string. Os demais foram conferidos apenas na tabela. A cobertura visual de todos os recursos, diálogos e condições da região ainda não está comprovada.

### Praia Oeste na versão 0.1.5

Após viajar para a Praia Oeste numa execução nova com o pacote atual, o painel de um coqueiro exibiu “Pegar Folhas de Palmeira”, “Pegar Cocos” e “Coqueiro”. Foi comparado em 1×, 2× e 3×. As bordas do painel e o texto permaneceram íntegros nos recortes observados. Esta verificação cobre esse painel e não todos os itens da praia.

### Selva do Rio Sul na versão 0.1.5

Na clareira a oeste da chegada, a interação com a grama mostrou “Colher grama” e “Grama”. O painel foi comparado em 1×, 2× e 3× sem as falhas de borda anteriores. “Árvore Desconhecida” também apareceu no percurso. Os recortes cobrem esses rótulos, não todos os recursos da selva.


A rodada mais recente repetiu a viagem às Planícies do Rio Leste pelo mapa da Ilha do Avião, varreu oito direções e percorreu caminhos cardeais mais longos. Os caminhos ao norte, oeste e leste não revelaram outros painéis. Ao sul, a passagem do cânion permaneceu acessível. O arbusto de algodão apareceu em outro ponto do percurso. A comparação 1×, 2× e 3× de “Planta Desconhecida” e “Pé de Trigo” segue limpa. O rótulo “Planícies do Rio Leste” foi conferido na seleção do mapa. As evidências locais ficam em `work/ilha2-024/leste-final-8dir-217-*`, `work/ilha2-024/leste-rota-longa-218-e`, `work/ilha2-024/leste-rota-longa-219-*`, `work/ilha2-024/leste-fresh-viajar-216` e `work/texturas-leste-151/`.

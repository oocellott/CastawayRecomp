# Relatório de progresso da tradução PT-BR

## Resumo

A chegada à Praia Leste e a ligação com a Selva do Rio Sul foram confirmadas em jogo. O objetivo “Encontrar a outra praia” ficou concluído no diário após reiniciar pelo cartão de teste. A revisão local comparou as telas e os painéis amostrados nas três escalas. Detalhes e evidências em [TRADUCAO.md](TRADUCAO.md) e [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md).

**Fechamento textual local da segunda ilha:** a auditoria comparou 292 linhas das planilhas de recursos, com 189 IDs únicos, à ISO e ao pacote PT-BR atual. Nenhum desses IDs continua na lista de lacunas; não houve divergência de texto nem de marcadores, e a busca lexical não encontrou os termos PT-PT verificados. O boot localizado curto chegou a 60/60 quadros. Isso fecha a tradução textual deste catálogo; 97 registros da planilha da Leste ainda estão marcados apenas como revisão textual e não contam como validação visual em jogo.

## Cobertura das tabelas

Contagem recalculada a partir do perfil americano SLUS_216.64 e das regras locais atuais.

| Indicador | Posições |
|---|---:|
| Total nos seis grupos | 16.255 |
| Vazias no original | 2.912 |
| Com conteúdo no original | 13.343 |
| Alteradas pelas regras PT-BR em relação à base usada | 10.345 |
| Mantidas sem adaptação (nomes, identificadores e controles) | 182 |
| Demais posições preenchidas mantidas da base | 2.816 |

As 182 posições representam 1,4% das posições preenchidas e são nomes, identificadores, controles e formatos numéricos; não são 182 frases aguardando tradução. Nesta rodada, 319 posições antes retidas receberam adaptação ou rótulo provisório em português. A contagem inclui repetições, rótulos internos e conteúdo compartilhado com outros jogos. Ela não mede tradução completa da campanha nem revisão humana. As 10.345 alterações incluem adaptações automáticas do glossário e substituições específicas.

| Grupo | Com conteúdo | Alteradas | Sem adaptação |
|---|---:|---:|---:|
| 0 | 10.032 | 7.845 | 17 |
| 1 | 104 | 104 | 0 |
| 2 | 26 | 10 | 4 |
| 3 | 2.609 | 1.830 | 161 |
| 4 | 556 | 556 | 0 |
| 5 | 16 | 0 | 0 |

## Posições preservadas

O arquivo [revisao-final.json](idiomas/revisao-final.json) registra as 182 posições preservadas sem adaptação.

O inventário de cada ID, seu texto original e a recomendação para manter ou revisar está em [RELATORIO-182-PENDENTES.md](RELATORIO-182-PENDENTES.md).

| Categoria registrada | Quantidade |
|---|---:|
| Nomes próprios ou raças | 131 |
| Texto já igual | 19 |
| Identificadores | 17 |
| Nome ou controle | 7 |
| Formato numérico | 4 |
| Rótulo ou controle | 4 |

As sete posições que antes apareciam como texto original sem adaptação agora têm redação PT-BR ou indicação provisória em português. Quando a ISO só contém `TEMP`, o rótulo informa que o conteúdo é provisório; não recupera uma descrição ausente da fonte. Os registros restantes devem ser avaliados em contexto caso apareçam nas telas, pois parte deles é nome próprio ou controle interno.

## Verificação visual

- Menus, criação de Sims, cartão, salvamento, chegada à primeira praia e partes do tutorial foram testados.
- Na segunda ilha, foram observados trechos da Praia Oeste, Caverna Escura, Passagem Íngreme, Selva da Rocha do Crânio e Planícies do Rio Oeste.
- Na Oeste, descoberta, novo livro e coleta de pêssegos foram comparados em 1×, 2× e 3×. Os recortes examinados não mostraram as linhas soltas anteriores.
- Nas Planícies do Rio Leste, a chegada foi refeita pelo mapa e a área foi varrida em oito direções. A passagem do cânion, o algodão, o trigo e a planta desconhecida foram vistos. O mapa confirmou que a Passagem do cânion retorna às Planícies do Rio Oeste. A planilha atual tem 177 registros: 80 associados a evidências visuais e 97 revisados apenas em texto. Os IDs podem compartilhar a mesma redação.
- Os registros locais são amostras. Não há inventário de todas as telas e interações da campanha que permita calcular uma porcentagem visual confiável.

## Continuação local dos ambientes da segunda ilha

Nas Planícies do Rio Leste, a planta desconhecida, o trigo e o algodão foram conferidos nas três escalas. Nas Planícies do Rio Oeste, grama, ação de colher e árvore desconhecida foram confirmadas em jogo. A revisão da rota da flor confirmou a Praia Oeste como ponto de partida. Um novo carregamento pelo cartão exibiu “Flor de hibisco amarelo” e as redações revisadas de dois objetivos do Manual de sobrevivência 2.

As evidências e os limites da amostra estão em [TRADUCAO.md](TRADUCAO.md) e [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md). A tradução textual dos 189 IDs únicos catalogados para a segunda ilha está fechada. A validação visual de todos os itens e interações ainda está em andamento; os 97 registros marcados apenas como revisão textual precisam ser vistos em jogo antes de declarar a ilha visualmente completa.

## Próximos focos

1. Usar a saída da Praia Leste pelo píer como ponto de partida para avançar na terceira ilha.
2. Conferir em jogo os 97 registros da Leste ainda sem evidência visual, incluindo cortes, acentuação e bordas dos painéis em 1×, 2× e 3×.
3. Conferir em contexto os nomes próprios e controles internos preservados, caso apareçam ao jogador.
4. Reiniciar e carregar pelo cartão para confirmar redações novas, pois estados rápidos podem restaurar textos antigos.

## Validação técnica

A montagem local conferiu as seis tabelas e seus marcadores. Os testes de idioma, HUD, interface e segurança passaram. O relatório [VALIDACAO-PLANICIES.csv](VALIDACAO-PLANICIES.csv) registra a comparação textual dos recursos esperados nas duas planícies. A presença visual de todos os itens continua sem confirmação.

Este relatório usa os registros locais disponíveis e não altera a versão ou a publicação do projeto.

## Rodada da Leste

A revisão textual reuniu 158 registros relacionados a recursos, objetos e ações em [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv). Alguns IDs compartilham a mesma redação. O relatório marca os textos coincidentes com capturas e distingue os demais registros revisados apenas na tabela.

Foram ajustados os textos de coleta de limões-sicilianos, limões, grama e laranjas-sanguíneas. A montagem das duas variantes conferiu 16.255 posições e os testes de idioma, HUD, interface e segurança passaram. A validação visual foi feita em cópia de teste com o gnome de necessidades do jogo. O recurso facilitou a exploração e não valida as condições normais de energia.


O mapa da Ilha do Avião mostrou quatro destinos nomeados. Praia Oeste, Selva do Avião, Caverna Escura e Planícies do Rio Leste foram identificadas durante as rodadas. A Praia do Píer foi alcançada pela jangada e conferida no menu de viagem. Isso fecha a localização das áreas nomeadas do mapa, enquanto a checagem de cada item e painel permanece em andamento.

## Rodada 0.1.5

A viagem à Praia Oeste foi repetida com o pacote atual a partir de uma partida carregada pelo cartão. “Pegar Folhas de Palmeira”, “Pegar Cocos” e “Coqueiro” foram vistos no painel e comparados em 1×, 2× e 3×. A margem das Planícies do Rio Oeste foi retomada pela Passagem do cânion e percorrida por uma rota oeste prolongada. A grama e a “Árvore Desconhecida” foram observadas; “Colher grama” e “Grama” passaram pela comparação em 1×, 2× e 3×. Não foi localizada outra transição nesse percurso. O mapa alterna entre Ilha do Avião e Ilha do Naufrágio.

À época da versão 0.1.5, 147 registros da planilha estavam revisados apenas em texto. A revisão local corrigiu a atribuição da flor à Praia Leste e confirmou a nova redação na trilha a partir da Praia Oeste. As capturas antigas que exibem “Pegar Relva” vieram de um estado rápido com uma tabela anterior.

## Revisão dos 97 registros textuais da Leste

Os 97 IDs únicos foram revisados contra o original e as regras PT-BR atuais. Não havia campo vazio nem ocorrência dos termos PT-PT incluídos na varredura. Oito IDs receberam refinamentos: seis para usar “laranja sanguínea” e “laranjeira sanguínea” sem hífen, um para “estela hieroglífica” e um para remover espaço sobrando de “Hieróglifo”. Os outros 89 textos foram mantidos.

A revisão também confirmou a distinção entre “limão” e “limão-siciliano”, os nomes “mangostão”/“mangostanzeiro” e o uso de “taro” para a raiz. As referências brasileiras consultadas usam “laranjas sanguíneas” [CATI](https://www.cati.sp.gov.br/portal/themes/unify/arquivos/produtos-e-servicos/acervo-tecnico/BT%20253%20-%20%20Diversifica%C3%A7%C3%A3o%20de%20cultivares%20copa%20de%20laranjeira%20e%20porta-enxertos%202_2024.pdf#page=33), “fruta-pão” [Embrapa](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/660111/1/Fruta-pao.pdf#page=5), “mangostão” e “mangostanzeiro” [Embrapa](https://www.embrapa.br/busca-de-publicacoes/-/publicacao/999909/mangostanzeiro-botanica-propagacao-cultivo-e-utilizacao), além de “taro” [Embrapa](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/983087/1/MANUAL-DE-PRODUCAO-DE-HORTALICAS-TRADICIONAIS.pdf#page=136).

A planilha e `idiomas/pt-BR.json` estão alinhados. Esses 97 registros continuam sem evidência visual individual em jogo; esta rodada fecha a revisão linguística e permite avançar para a terceira ilha sem declarar a validação visual completa da segunda.

## Primeira rodada textual da terceira ilha

A nova planilha local [VALIDACAO-TERCEIRA-ILHA.csv](VALIDACAO-TERCEIRA-ILHA.csv) contém 114 IDs: 26 rótulos de área, 36 registros do diário e objetivos e 52 textos relacionados de itens e notificações. As colunas distinguem revisão textual de presença TEMP pendente. Nenhuma linha foi marcada como visualmente confirmada.

Foram corrigidos os nomes das Planícies dos Gêiseres, do Mirante do Vulcão, do Teatro Antigo e da Poça de Maré; o objetivo e a notificação de chegada agora dizem “terceira ilha”. “Cume do Vulcão” foi alinhado entre mapa, objetivo e aviso de conclusão. Também foram refinados o nome da coroa do Rei Lhama, a tradução de fonte termal, duas descrições de diário e os rótulos dos gêiseres. A tabela PT-BR contém as alterações; não houve alteração de versão nem publicação.

A execução curta localizada terminou em 60/60 quadros e a captura mostra apenas a tela inicial. A revisão das 114 linhas é textual, e a conferência dos painéis e texturas da terceira ilha em 1×, 2× e 3× segue pendente.

## Segunda rodada textual bruta da terceira ilha

A rodada acrescentou 37 IDs de hieróglifos, mapa do tesouro, notificações, diário, vulcão, plataformas e canoa. A descrição da espada de Barba Barba que permanecia em inglês foi traduzida, e houve ajustes de consistência nos nomes ao norte e ao sul do vulcão, na coroa do Rei Lhama, no manuscrito e nos textos de tesouro. Os marcadores de controle dos textos alterados foram preservados.

Os saves e estados locais disponíveis não levaram à terceira ilha. Nenhum registro foi marcado como visualmente validado; a inspeção de painéis, cortes, cantos e bordas em 1×, 2× e 3× segue pendente. Não houve alteração de versão nem publicação.

## Auditoria do conteúdo textual da terceira ilha

O cruzamento das tabelas da ISO com as referências a locais, objetivos, diário, lhamas, hieróglifos, tesouro e canoa encontrou mais um diálogo compartilhado (`0:8728`), já traduzido. A comparação da planilha com o JSON ativo revelou 12 traduções sem vínculo por ID; os rótulos de área, o trono do Rei Lhama e o aviso de descoberta da ilha foram conectados. A varredura final também encontrou duas descrições do mapa do tesouro (`0:1821` e `0:3076`) e o aviso de desbloqueio do diário de Barba Barba (`0:7473`), já traduzidos no JSON, mas ausentes da planilha. Também identificou a mensagem compartilhada sobre o Capitão Bigodes (`0:8723`), que estava em português de Portugal e recebeu adaptação brasileira. A planilha reúne agora 156 IDs únicos, todos associados a texto PT-BR; não há registro igual ao original em inglês. As três variantes duplicadas dos nomes das praias e da selva do vulcão foram alinhadas.

Dezoito registros cuja coluna portuguesa da ISO está marcada como TEMP receberam tradução PT-BR; só a presença deles no jogo ainda não foi confirmada. Os demais resultados da busca foram comandos de depuração ou textos de diários das ilhas anteriores. Nenhuma linha foi marcada como validação visual; a terceira ilha ainda precisa de acesso em jogo para confirmar os textos exibidos e as texturas.

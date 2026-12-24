# Relatório de progresso da tradução PT-BR

## Resumo

A tabela PT-BR está integrada e passa pela validação estrutural. A campanha ainda não foi revisada integralmente em jogo. A versão 0.1.5 acrescenta verificações na Praia Oeste e na Selva do Rio Sul; a Praia Leste e vários itens da Leste continuam pendentes de confirmação visual.

## Cobertura das tabelas

Contagem recalculada a partir do perfil americano SLUS_216.64 e das regras locais atuais.

| Indicador | Posições |
|---|---:|
| Total nos seis grupos | 16.255 |
| Vazias no original | 2.912 |
| Com conteúdo no original | 13.343 |
| Alteradas pelas regras PT-BR em relação à base usada | 9.989 |
| Mantidas em inglês por lacuna detectada | 502 |
| Demais posições preenchidas mantidas da base | 2.852 |

As 502 posições representam 3,8% das posições preenchidas. Assim, 96,2% não estão marcadas como lacuna pelo mecanismo. Essa medida inclui nomes, textos idênticos ao inglês, repetições, rótulos internos e conteúdo compartilhado com outros jogos. Ela não mede tradução completa da campanha nem revisão humana. As 9.989 alterações incluem adaptações automáticas do glossário e substituições específicas.

| Grupo | Com conteúdo | Alteradas | Lacunas mantidas |
|---|---:|---:|---:|
| 0 | 10.032 | 7.544 | 299 |
| 1 | 104 | 104 | 0 |
| 2 | 26 | 10 | 4 |
| 3 | 2.609 | 1.775 | 199 |
| 4 | 556 | 556 | 0 |
| 5 | 16 | 0 | 0 |

## Lacunas registradas

O arquivo [revisao-final.json](idiomas/revisao-final.json) registra as 502 posições mantidas em inglês.

| Categoria registrada | Quantidade |
|---|---:|
| Sentinelas internas | 192 |
| Nomes próprios ou raças | 133 |
| Marcadores provisórios | 78 |
| Diagnóstico | 21 |
| Identificadores | 17 |
| Instruções internas | 14 |
| Nome ou controle | 9 |
| Original não adaptado | 8 |
| Texto já igual | 20 |
| Formato numérico | 4 |
| Rótulo ou controle | 4 |
| Rótulo provisório | 2 |

As oito posições classificadas como original não adaptado merecem triagem. São 0:5065, 0:5104, 0:5118, 0:5119, 0:5122, 0:5125, 0:5286 e 3:243. Várias contêm texto TEMP. Antes de traduzir, confirmar se aparecem no jogo e se há conteúdo válido a recuperar. As duas posições de rótulo provisório são 0:2343 e 0:2363.

## Verificação visual

- Menus, criação de Sims, cartão, salvamento, chegada à primeira praia e partes do tutorial foram testados.
- Na segunda ilha, foram observados trechos da Praia Oeste, Caverna Escura, Passagem Íngreme, Selva da Rocha do Crânio e Planícies do Rio Oeste.
- Na Oeste, descoberta, novo livro e coleta de pêssegos foram comparados em 1×, 2× e 3×. Os recortes examinados não mostraram as linhas soltas anteriores.
- Nas Planícies do Rio Leste, a chegada foi refeita pelo mapa e a área foi varrida em oito direções. A passagem do cânion, algodão, trigo e planta desconhecida foram vistos. Os textos da planta desconhecida e do trigo foram comparados em 1×, 2× e 3×. A saída para a Selva do Rio Sul também foi alcançada. A varredura cobre a área de chegada e esses rótulos. Caminhos mais longos ao norte, oeste e leste não revelaram outros painéis, enquanto ao sul a Passagem do Cânion permaneceu acessível. A planilha tem 173 registros, com 24 linhas ligadas a textos observados em capturas e 149 revisadas apenas na tabela, portanto nem todos os itens foram confirmados visualmente.
- Os registros locais são amostras. Não há inventário de todas as telas e interações da campanha que permita calcular uma porcentagem visual confiável.

## Próximos focos

1. Continuar a inspeção dos recursos da Leste ainda sem correspondência em captura. A chegada, a passagem, o algodão, o trigo, a planta desconhecida e a saída para a Selva do Rio Sul já foram observados.
2. Seguir pela Selva do Rio Sul e Praia Leste, depois pelas demais ilhas, registrando textos novos em objetivos, diários, viagens e fabricação.
3. Investigar as oito entradas não adaptadas e os dois rótulos provisórios, além de uma amostra dos demais marcadores que possam aparecer ao jogador.
4. Conferir textos longos, cortes, acentuação e ícones de controle em telas reais. Reiniciar e carregar pelo cartão para confirmar redações novas, pois estados rápidos podem restaurar textos antigos.

## Validação técnica

A montagem local conferiu as seis tabelas e seus marcadores. Os testes de idioma, HUD, interface e segurança passaram. O relatório [VALIDACAO-PLANICIES.csv](VALIDACAO-PLANICIES.csv) registra a comparação textual dos recursos esperados nas duas planícies. A presença visual de todos os itens continua sem confirmação.

Este relatório usa os registros locais disponíveis e não altera a versão ou a publicação do projeto.

## Rodada da Leste

A revisão textual reuniu 158 registros relacionados a recursos, objetos e ações em [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv). Alguns IDs compartilham a mesma redação. O relatório marca os textos coincidentes com capturas e distingue os demais registros revisados apenas na tabela.

Foram ajustados os textos de coleta de limões-sicilianos, limões, grama e laranjas-sanguíneas. A montagem das duas variantes conferiu 16.255 posições e os testes de idioma, HUD, interface e segurança passaram. A validação visual foi feita em cópia de teste com o gnome de necessidades do jogo. O recurso facilitou a exploração e não valida as condições normais de energia.


O mapa da Ilha do Avião mostrou quatro destinos nomeados. Praia Oeste, Selva do Avião, Caverna Escura e Planícies do Rio Leste foram identificadas durante as rodadas. A Praia do Píer foi alcançada pela jangada e conferida no menu de viagem. Isso fecha a localização das áreas nomeadas do mapa, enquanto a checagem de cada item e painel permanece em andamento.

## Rodada 0.1.5

A viagem à Praia Oeste foi repetida com o pacote atual a partir de uma partida carregada pelo cartão. “Pegar Folhas de Palmeira”, “Pegar Cocos” e “Coqueiro” foram vistos no painel e comparados em 1×, 2× e 3×. A Selva do Rio Sul foi retomada pela Passagem do Cânion e percorrida por uma rota oeste prolongada. A grama e a “Árvore Desconhecida” foram observadas; “Colher grama” e “Grama” passaram pela comparação em 1×, 2× e 3×. Não foi localizada outra transição nesse percurso. O mapa alterna entre Ilha do Avião e Ilha do Naufrágio.

A rota da Praia Leste ainda depende de uma execução sem o estado rápido antigo que mostrava “Pegar Relva”. O pacote atual usa “Colher grama”, confirmado na tabela e observado na Selva do Rio Sul, mas a tela dessa praia não foi revalidada em contexto. Das 173 posições da planilha da Leste, 149 permanecem revisão textual sem correspondência visual. A versão 0.1.5 registra o progresso, sem afirmar que a validação integral da segunda ilha terminou.

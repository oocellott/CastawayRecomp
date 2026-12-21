# Da praia à selva

Na chegada à selva, o maior intervalo entre atualizações caiu de **73,39 para 16,69 ms** depois da correção do cache de texturas. A medição cobre duas execuções de aproximadamente quatro segundos, uma por configuração, a partir do mesmo estado local. Uma sessão mais longa pode apresentar outros picos.

## Estabilidade na chegada

O cache de texturas descartava entradas que ainda cabiam na memória. Quando o desenho em andamento ainda usava uma dessas entradas, o programa enviava os comandos acumulados à GPU para liberar o espaço. O perfil Vulkan do projeto agora mantém essas entradas e só descarta as que ocupam a próxima região de escrita. A proteção contra sobrescrever texturas em uso foi mantida.

| Medida em janela, da atualização 10.320 à 10.560 | Antes da correção | Depois |
|---|---:|---:|
| Envios à GPU no processo | 1.492 | 135 |
| Mediana dos intervalos | 16,79 ms | 16,61 ms |
| Percentil 95 | 16,85 ms | 16,66 ms |
| Maior intervalo | 73,39 ms | 16,69 ms |
| Intervalos acima de 33,33 ms | 4 | 0 |
| Áudio com ajuste de duração | 0,47 s | 0,00 s |
| Amostras de áudio descartadas | 0 | 0 |
| Imagens novas / atualizações | 119 / 240 | 119 / 240 |
| Ciclos simulados ao terminar | 51.957.552.994 | 51.957.552.994 |

As duas execuções usaram Vulkan 16 × 16 em resolução nativa, pré-carga em RAM, áudio e limitador normal. Cada log teve 239 intervalos consecutivos. O teste mede o tempo de atualização do runtime. O monitor pode exibir a mesma imagem em várias atualizações. Foram cerca de **30 imagens novas por segundo**. O jogo segue com a temporização original, sem desbloqueio de 60 FPS.

## Leituras da ISO

Em uma corrida na praia, uma leitura de dois setores, 4 KiB, levou 3,76 s. O registro de apresentação mostrou uma pausa de 3,75 s na mesma região. Outras leituras levaram de 4,8 a 22,6 ms. A origem exata da demora no armazenamento não foi isolada.

O modo RAM lê os setores ocupados pelos arquivos entre o primeiro e o último arquivo da edição validada. Reserva aproximadamente 1,05 GiB durante a execução e mantém a ISO aberta. O índice e as leituras fora desse intervalo continuam na ISO. A primeira pré-carga observada levou 8,65 s. Com os dados já disponíveis no cache do Windows, as pré-cargas seguintes chegaram a cerca de 0,27 s. Não há cópia permanente dos arquivos de dados criada por esse modo.

Se o formato do disco for inesperado, faltar memória ou a leitura ficar incompleta, o programa mantém o leitor original. A verificação exige espaço para os dados mais 3 GiB disponíveis tanto em memória física quanto no limite de alocação do Windows. Não há alteração de configuração do sistema.

### Travessia completa do trecho de teste

O estado inicial contém a personagem abrindo a passagem na praia. A última captura mostra a confirmação de exploração da selva. O roteiro comparou a leitura direta e a pré-carga na versão corrigida, sem janela, com o mesmo perfil de vídeo e sem salvar durante a medição. A máquina já havia acessado a área antes do teste.

| Medida nas 920 atualizações | ISO direta | RAM |
|---|---:|---:|
| Leituras do jogo | 494 | 494 |
| Leituras atendidas pela pré-carga | 0 | 494 |
| Total de bytes lidos pelo jogo | 13.119.488 | 13.119.488 |
| Tempo acumulado nas leituras | 6,2435 ms | 0,6730 ms |
| Leitura mais demorada | 0,0815 ms | 0,0063 ms |
| Pré-carga antes da partida | 0 ms | 272,2 ms |
| Envios à GPU | 920 | 920 |
| Imagens novas | 435 | 435 |
| Maior intervalo registrado sem janela após 36 atualizações | 32,74 ms | 39,72 ms |

A pré-carga retirou o acesso direto à ISO dessas 494 leituras. Com o armazenamento já aquecido, o tempo economizado nas leituras ficou abaixo do custo de preparação. O benefício esperado é evitar pausas quando uma nova leitura precisa esperar pelo disco. O resultado sem janela também mostra variação no tempo de renderização. Esses intervalos incluem a execução livre e a coleta de capturas e não equivalem ao ritmo em janela.

Os dois modos chegaram a 52.843.180.398 ciclos simulados. As cinco capturas das atualizações 10.000, 10.200, 10.400, 10.600 e 10.736 coincidiram byte a byte entre os modos e com a execução anterior à correção gráfica. Houve seis intervalos de quatro ou mais atualizações entre imagens novas durante o percurso, que inclui a tela de carregamento. Ainda faltam a volta à praia, viagens entre ilhas e sessões longas.

## Repetir os testes

- `.\Testar.cmd -Transicoes` usa o arquivo privado `bench/trilha.state`, já disponível nesta máquina. Roda duas vezes sem janela, em pastas novas, com limite de 30 segundos por processo. Os resultados ficam em `runs/trilha-*/report.json`, junto das pastas `iso` e `ram`. Se não houver memória para a pré-carga, o jogo usa o disco e o teste informa que não conseguiu fazer a comparação.
- Para comparar o comportamento gráfico anterior sem trocar o perfil de vídeo, defina `$env:CASTAWAY_KEEP_UPLOADS='0'` só no terminal de teste. Remova a variável com `Remove-Item Env:\CASTAWAY_KEEP_UPLOADS` ao terminar. A seleção de leitura é independente.
- Nesta máquina, `Jogar.cmd` usa a preferência `{"leitura":"ram"}` em `leitura.local.json` na pasta de trabalho. Nas instalações sem essa preferência, o padrão é a leitura direta. Use `.\Jogar.cmd -Leitura Iso` para desativar a pré-carga uma vez.
- O teste sintético `tests/cache.py` usa o compilador portátil para conferir colisões, descarte, proteção de entradas em uso, 2.000 inserções, memória insuficiente, carga incompleta e limites de leitura. Não abre o jogo.

Em uma instalação nova, o roteiro mais longo `.\Testar.cmd -Ilha` cria o estado da praia. A preparação opcional abaixo tenta reproduzir a coleta de madeira, o descanso e a aproximação da trilha a partir desse estado. Execute na pasta do projeto após ajustar o caminho de trabalho, se necessário. A preparação contínua em uma instalação nova ainda precisa de validação. Os testes desta rodada criaram o estado em etapas curtas.

```powershell
$motor = (Resolve-Path '.\local\ps2-native-recomp-main').Path
$iso = (Get-Content '.\local\castaway.local.json' -Raw | ConvertFrom-Json).iso
& "$motor\tools\portable\python\python.exe" -I -X utf8 .\tests\transicoes.py --engine $motor --iso $iso --prepare
```

O arquivo de estado e o cartão de teste ficam separados do cartão pessoal. Evite publicar as capturas, a ISO, os estados e os dados gerados pelo jogo.

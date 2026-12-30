# Primeira rodada de desempenho e estabilidade

**O perfil Vulkan reduziu o custo de processamento nas duas cenas testadas.** A medição foi feita em Windows x64 com Ryzen 5 5600, Radeon RX 9060 XT e 16 GB de RAM. A frequência original do jogo foi preservada. O resultado se aplica a esta máquina e a estes trechos.

## Tempo por atualização em milissegundos

Quanto menor o tempo, maior a folga para manter o ritmo do jogo. Cada valor abaixo é a média de 144 atualizações de uma execução sem limite de velocidade. O ganho usa a mediana de três execuções por perfil.

| Cena | Direct3D 12 original | Vulkan 16 × 16 | Redução da mediana |
|---|---|---|---|
| Coleta na praia | 5,46 · 5,48 · 5,66 | 4,45 · 4,47 · 4,50 | **18,4%** (5,48 → 4,47 ms) |
| Criação de personagem | 4,71 · 4,61 · 4,70 | 3,99 · 3,95 · 3,99 | **15,1%** (4,70 → 3,99 ms) |

As execuções sem janela usaram três threads do runtime, resolução nativa, um cartão de teste e um estado local por cena. Cada trecho teve 36 atualizações de aquecimento, 144 medidas e 8 finais. A ordem dos perfis foi alternada. A medição exclui abertura do processo e compilação inicial de shaders. Os números indicam trabalho por atualização e não servem como previsão de FPS na tela.

Os pares chegaram ao mesmo número de ciclos simulados. Em quatro capturas de 640 × 447 por cena e repetição, houve pequenas diferenças de cor em 115 pixels na praia e 135 na criação, de 1.144.320 pixels comparados por cena. A maior diferença por canal foi 8 em 255. A inspeção visual das duas cenas não revelou deformações novas. A comparação não cobre todas as texturas, efeitos ou áreas do jogo.

## Teste em janela

O teste de aproximadamente quatro segundos começou com a restauração de um estado na praia. Foram 119 imagens novas em 240 atualizações de vídeo, perto de 30 imagens por segundo. Entre as 239 medições consecutivas, a mediana foi de 16,69 ms e o percentil 95 foi de 16,74 ms. Houve três picos acima de 33 ms logo após restaurar o estado, com máximo de 53,33 ms. O registro indica espera pela thread da janela nesses picos. O áudio usou ajuste de duração, sem esvaziar a fila nem descartar amostras. A qualidade sonora não foi avaliada por escuta.

A travessia normal da praia até a selva, amostras de áreas da segunda ilha e uma sessão contínua de dois minutos foram medidas depois, conforme a seção abaixo. A validação ainda não cobre uma campanha contínua por todas as ilhas. Não houve desbloqueio de FPS.

## Limite de imagens em voo no Vulkan

Em uma comparação curta do mesmo estado local, a janela percorreu as atualizações 10.320 a 10.560 em Vulkan 16 × 16, com modo de apresentação Immediate. Foram comparados o limite padrão do runtime e `PS2_FRAME_LATENCY=1`, em execuções de aproximadamente quatro segundos. Os dois trechos tiveram 239 intervalos medidos e nenhum acima de 33,3 ms.

| Perfil | Mediana | Percentil 95 | Máximo | Intervalos acima de 33,3 ms |
|---|---:|---:|---:|---:|
| Padrão | 16,60 ms | 16,65 ms | 16,68 ms | 0 |
| Latência 1 | 16,61 ms | 16,67 ms | 16,69 ms | 0 |

O limite 1 não melhorou a regularidade neste trecho. A aquisição da imagem levou cerca de 1,2–1,5 ms, o envio à GPU 2,0–2,7 ms e a apresentação 0,1–0,2 ms nos dois perfis. A espera média pelo áudio ficou em aproximadamente 13,3 ms por atualização. Não há evidência de que reduzir a fila de apresentação ataque os picos observados ao restaurar estado; o perfil padrão foi mantido. Essa comparação curta não substitui a validação de uma travessia real entre áreas.

## Travessia e áreas adicionais

A travessia da praia até a selva foi repetida em janela, com Vulkan 16 × 16, leitura em RAM e áudio. O registro cobriu 919 intervalos em cerca de 15,3 segundos. Usei somente o registro por quadro; a instrumentação de engasgos e capturas de imagem ficou desligada.

| Percurso | Mediana | Percentil 95 | Percentil 99 | Máximo | Acima de 33,3 ms | Áudio ajustado |
|---|---:|---:|---:|---:|---:|---:|
| Praia até selva | 16,65 ms | 16,70 ms | 16,72 ms | 16,74 ms | 0 | 0,13 s |

Não houve silêncio por fila vazia nem amostras de áudio descartadas. Um ensaio anterior com cinco capturas PPM de diagnóstico registrou um quadro de 39,12 ms logo após a captura do quadro 10.600. Esse pico não apareceu nas duas repetições sem capturas; as imagens de diagnóstico podem forçar uma leitura síncrona da GPU e não foram usadas na referência final.

Também medi 239 intervalos em seis estados independentes da segunda ilha. Cada ponto foi executado por cerca de quatro segundos, com a mesma configuração e sem capturar imagens durante a medição.

| Área | Percentil 95 | Máximo | Acima de 33,3 ms | Áudio ajustado |
|---|---:|---:|---:|---:|
| Selva central | 16,65 ms | 16,68 ms | 0 | 0,00 s |
| Chegada à caverna | 16,67 ms | 16,71 ms | 0 | 0,34 s |
| Interior da caverna | 16,66 ms | 16,69 ms | 0 | 0,00 s |
| Planície leste | 16,67 ms | 16,69 ms | 0 | 0,00 s |
| Chegada à planície oeste | 16,67 ms | 16,69 ms | 0 | 0,19 s |
| Ponte | 16,66 ms | 16,69 ms | 0 | 0,15 s |

Em todos os seis pontos, o áudio não ficou sem dados e nenhuma amostra foi descartada. As áreas da segunda ilha foram verificadas por estados separados; esses testes não equivalem a atravessar toda a ilha em uma única sessão.

### Sessão contínua de dois minutos

Fiz uma sessão sem entradas no estado da ponte, em janela e com o runtime normal, registrando apenas os tempos por quadro. Foram 7.199 intervalos em 122 segundos até o encerramento normal.

| Mediana | Percentil 95 | Percentil 99 | Máximo | Acima de 33,3 ms | Memória máxima |
|---:|---:|---:|---:|---:|---:|
| 16,68 ms | 16,73 ms | 16,80 ms | 17,89 ms | 0 | 1.483 MiB |

O áudio não ficou sem dados nem descartou amostras; 0,13 s foi ajustado ao longo da sessão. A memória permaneceu entre aproximadamente 1.479 e 1.483 MiB depois dos primeiros 30 segundos, sem crescimento contínuo visível. Esse teste verifica a permanência num estado carregado; não substitui um percurso interativo longo.

As medições não indicaram um gargalo persistente na apresentação que justifique alterar o runtime agora. O teste da fila de apresentação também não mostrou ganho com latência 1. Mantive as configurações atuais e não alterei o código de execução nesta rodada.

## Repetir o teste

Na pasta do projeto, execute `.\Testar.cmd -Desempenho`. Por padrão há uma execução por perfil e cena. Use `.\Testar.cmd -Desempenho -Repeticoes 3` para repetir o protocolo da tabela. A saída fica em `runs/medicao-*` na pasta de trabalho, com `report.json`, logs e capturas PPM. Feche outras instâncias do jogo e programas pesados antes de comparar os resultados.

A instalação atual já possui os dois estados em `bench/`. Em uma instalação nova, o roteiro opcional mais longo `.\Testar.cmd -Ilha` prepara os estados durante a criação da personagem e o retorno à praia. O teste curto informa se falta algum estado. Nenhum deles vai no ZIP.

## Proteções

- Se o adaptador Vulkan não puder iniciar, o runtime tenta Direct3D 12. O perfil original foi testado separadamente. Não foi provocada uma falha real do driver.
- Uma parada interna inesperada sinaliza erro ao script. Fechar a janela, sair pelo menu, sair pelo próprio jogo e atingir o limite de teste permanecem encerramentos normais.
- O bloqueio entre compilação e execução foi conferido com um bloqueio exclusivo de teste. O segundo processo interrompeu a operação antes de abrir o jogo.
- O teste automatizado usa arquivos próprios. O cartão pessoal fica separado das medições.

## Próxima etapa: 60 FPS

O ensaio do primeiro patch, com capturas alinhadas por estado, está em [PLANO-60FPS.md](PLANO-60FPS.md). Ele alcançou quase 60 imagens por segundo em duas cenas curtas, mas também acelerou o avanço visual do jogo e falhou no critério de sincronização. O modo continua bloqueado até separar a atualização da lógica da renderização.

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

Ainda falta medir a transição normal entre áreas e verificar se os picos também ocorrem fora da restauração de estados. Não houve teste prolongado nem desbloqueio de FPS nesta rodada.

## Repetir o teste

Na pasta do projeto, execute `.\Testar.cmd -Desempenho`. Por padrão há uma execução por perfil e cena. Use `.\Testar.cmd -Desempenho -Repeticoes 3` para repetir o protocolo da tabela. A saída fica em `runs/medicao-*` na pasta de trabalho, com `report.json`, logs e capturas PPM. Feche outras instâncias do jogo e programas pesados antes de comparar os resultados.

A instalação atual já possui os dois estados em `bench/`. Em uma instalação nova, o roteiro opcional mais longo `.\Testar.cmd -Ilha` prepara os estados durante a criação da personagem e o retorno à praia. O teste curto informa se falta algum estado. Nenhum deles vai no ZIP.

## Proteções

- Se o adaptador Vulkan não puder iniciar, o runtime tenta Direct3D 12. O perfil original foi testado separadamente. Não foi provocada uma falha real do driver.
- Uma parada interna inesperada sinaliza erro ao script. Fechar a janela, sair pelo menu, sair pelo próprio jogo e atingir o limite de teste permanecem encerramentos normais.
- O bloqueio entre compilação e execução foi conferido com um bloqueio exclusivo de teste. O segundo processo interrompeu a operação antes de abrir o jogo.
- O teste automatizado usa arquivos próprios. O cartão pessoal fica separado das medições.

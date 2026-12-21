# Registro da primeira versão jogável

## Escopo confirmado

No Windows x64 com Direct3D 12, a versão local de **Castaway Recomp** chegou à primeira praia, respondeu à movimentação em duas direções e executou a ação de pegar madeira. As entradas de controle foram enviadas pelo próprio testador. A confirmação visual foi feita pelas capturas do runtime.

| Teste | Resultado observado |
|---|---|
| Inicialização | Logo da EA, título, cartão de memória e menu na praia |
| Novo jogo | Barco, criação de uma Sim e seleção da profissão de guarda florestal |
| Gravação | O jogo mostrou “Save Successful”. O cartão de teste teve 7 arquivos na pasta BASLUS-21664 e passou pela checagem de estrutura e ECC |
| Nova execução | O jogo exibiu “Load Successful” ao ler o mesmo cartão, depois mostrou a sequência do naufrágio |
| Ilha | A Sim correu, mudou de direção, chegou a um pedaço de madeira e fez a coleta |
| Janela | A janela e o dispositivo de áudio estéreo a 48 kHz foram inicializados. O log da abertura de 360 atualizações registrou zero amostras descartadas |

## Como reproduzir

Rode `.\Testar.cmd -Ilha` com a ISO já configurada. Cada uma das duas execuções começa no boot do jogo e termina no limite de 6.400 atualizações. A segunda usa o cartão escrito pela primeira. O teste não lê o cartão pessoal e não usa estados rápidos para reproduzir a partida.

O teste automático confere a saída dos processos, o número de atualizações, imagens com variação de cor, a alteração do cartão e a presença da pasta de save. O roteiro usa tempos fixos. O fechamento correto do processo não garante sozinho que as entradas levaram à tela desejada. Verifique os PNGs na pasta indicada ao fim do teste.

| Captura | Conteúdo a conferir |
|---|---|
| `salvar/frame_02400.png` | Menu |
| `salvar/frame_03600.png` | Criação de personagem |
| `salvar/frame_06400.png` | Gravação confirmada |
| `carregar/frame_02400.png` | Leitura confirmada |
| `carregar/frame_05600.png` | Corrida na praia |
| `carregar/frame_05900.png` | Interação com madeira |
| `carregar/frame_06100.png` | Animação de coleta |

## Detalhes de compilação

O ELF de 4.260.428 bytes tem ponto de entrada em `0x00100008` e CRC do PCSX2 `6DF2F39E`. As três primeiras execuções pararam nas atualizações 96, 102 e 226, nos endereços `0x00344278`, `0x00344218` e `0x003442A0`. Os destinos aparecem na tabela de chamadas indiretas em RAM a partir de `0x00529820`. Os 39 endereços não nulos do intervalo até `0x005298C4` foram incluídos em `config/entries.txt`. Só use esse perfil com o ELF correspondente.

O compilador gerou 229 unidades de C++ para o processador principal. Após os testes de exploração, o executável local incorporou 157 programas de VU1. A contagem depende dos trechos já visitados na máquina. O runtime continua responsável pela simulação de componentes do PS2 e pode compilar novas rotinas em janela.

## Launcher no Windows

O teste da interface verifica a seleção de 1× a 4×, janela e tela cheia, o bloqueio de 60 FPS, a escrita das preferências numa pasta temporária e o painel de controles. A execução integrada inicia o jogo em janela com o perfil de teste, usa um cartão descartável e volta à interface. Foram 150 atualizações em 2× com Vulkan. As inicializações em 3× e 4× chegaram a 90 atualizações cada sem janela. A abertura em tela cheia foi verificada no comando montado, sem ocupar o monitor durante o teste.

Para repetir a verificação visual, execute estes comandos na pasta do projeto. Acrescente `--smoke` ao último comando para incluir a execução de 150 atualizações.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\launcher\build.ps1 -TestBuild
$preview = Join-Path $env:TEMP 'Castaway-launcher.png'
& .\Castaway.Tests.exe $preview
```

## Limites desta versão

As duas execuções do teste da ilha registraram 3.116 e 3.143 imagens novas em 6.400 atualizações cada. O jogo produziu em média uma imagem nova a cada duas atualizações. Não foi aplicado desbloqueio de FPS. A frequência real durante uma partida completa ainda precisa ser medida.

Ainda faltam testes prolongados com teclado e controle físico, sincronização do áudio ao longo da partida, construção, transições entre ilhas, salvamento após a exploração e conclusão da campanha. A gravação confirmada é a da tripulação antes do naufrágio. O próximo teste útil é salvar após coletar um recurso, reiniciar e conferir a posição e o inventário.

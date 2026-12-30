# Castaway Recomp

Protótipo para Windows x64 de **The Sims 2: Castaway** de PlayStation 2. O perfil aceita somente a edição norte-americana `SLUS_216.64`, versão 1.00 NTSC. Cada pessoa usa sua própria ISO.

A versão pública atual é **0.1.6**. Ela inclui a revisão PT-BR do catálogo e segue em validação visual. Consulte o [registro 0.1.6](VALIDACAO-0.1.6.md) para ver o escopo e as limitações conhecidas. Para instalações anteriores, consulte a [migração e a correspondência das versões](VERSIONAMENTO.md).

## Instalar no Windows

1. Baixe **[Castaway-Setup.exe na página de versões](https://github.com/oocellott/CastawayRecomp/releases/latest)** e execute o instalador. Informe uma pasta no disco desejado, como `D:\\CastawayRecomp`, ou use **Procurar**. Ele cria um atalho no menu Iniciar e, se você quiser, outro na área de trabalho.
2. Abra o launcher, clique em **Localizar a ISO** e escolha sua imagem original USA/Canada. Clique em **Jogar** e confirme a preparação. A primeira vez exige internet, espaço para as ferramentas e tempo para compilar o jogo no seu computador.
3. Escolha o idioma, a resolução e o modo de tela. Mantenha o disco da ISO conectado. Comece com a resolução nativa se tiver problemas de desempenho.

Este é um projeto experimental e independente, sem vínculo com a Electronic Arts. O instalador requer Windows x64 e .NET Framework 4.8. Cada usuário fornece sua própria ISO. O instalador não contém a imagem de disco, o jogo compilado nem saves. A tradução brasileira segue em revisão e o modo de 60 FPS continua bloqueado; o [plano técnico local](PLANO-60FPS.md) registra a investigação em andamento.

**Atualização** • Clique em **Buscar atualizações** para consultar a última versão estável no GitHub. Quando houver um instalador oficial com SHA-256 publicado, o launcher oferece baixar, verificar e instalar a atualização. O instalador preserva os dados locais. A consulta é manual. Se não houver digest válido, use a página da versão.

**Dados e remoção** • O padrão é `%LOCALAPPDATA%\Programs\CastawayRecomp`. A pasta `app` contém o launcher e `local-seguro` guarda a compilação, os saves e as preferências. O instalador lembra o destino para atualizações. Escolha uma pasta local com permissões privadas do Windows. Para desinstalar, abra o instalador e clique em **Remover**. Ele preserva os dados.


Na atualização de uma instalação anterior, saves e preferências são copiados quando as permissões permitem. A compilação antiga permanece na pasta anterior e será preparada novamente. Localize a ISO outra vez no launcher. Se a migração avisar sobre permissões inseguras, mantenha a pasta antiga e copie o cartão `saves\SLUS-21664\castaway.ps2` depois de conferir suas permissões. Instalações inseguras exigem outro destino privado.

## Abrir a partir do projeto compilado

1. Mantenha a unidade da ISO conectada. Abra **Castaway.exe** na pasta do projeto, escolha o idioma, a resolução e o modo de tela e clique em **Jogar**. Use **ISO localizada** para trocar o arquivo. Se a unidade estiver desconectada, clique em **Localizar a ISO**.
2. Na tela de título, aperte **Esc** para enviar Start. Use **Enter** ou **Espaço** para confirmar.
3. Se o jogo oferecer carregar dados, selecione o primeiro cartão. Com uma partida salva, escolha **Continuar**. Para começar do zero, use **↓** para selecionar **Novo jogo** e leia o aviso antes de confirmar. Salvar uma nova partida pode substituir a anterior.

| Ação | Tecla |
|---|---|
| Start / Select | Esc / Tab |
| Direcional | Setas |
| Analógicos esquerdo e direito | WASD e IJKL |
| X / círculo | Enter ou Espaço / E |
| Quadrado / triângulo | Botões esquerdo e direito do mouse |
| L1 / R1 | Shift esquerdo / F |
| Menu de controles do runtime | F1 |
| Salvar / carregar estado rápido | F5 / F8 |
| Alternar tela cheia | F11 |

O cartão pessoal fica em `saves/SLUS-21664/castaway.ps2` dentro da pasta de trabalho. O lançador cria um cartão vazio formatado apenas se o arquivo ainda não existir. Estados rápidos ficam nessa mesma pasta. Mantenha cópias de segurança dos saves antes de trocar de versão. O teste automatizado usa outro cartão.

## Idioma do jogo

O launcher oferece **PT-BR** (padrão inicial, em revisão), **PT-PT** (textos da ISO americana) e **Inglês** (original). Algumas posições ainda usam o original. Áudio, vídeos e textos incorporados a imagens permanecem no idioma original. O idioma escolhido fica salvo junto com as opções de vídeo.

Para trocar, salve pelo menu do jogo, feche a partida, escolha o idioma e clique em **Jogar**. Use o cartão de memória para continuar. O atalho **F8** pode restaurar o idioma antigo junto com o estado rápido. A ISO permanece intacta.

No terminal, use `./Jogar.cmd -Idioma pt-BR`, `./Jogar.cmd -Idioma pt-PT` ou `./Jogar.cmd -Idioma en-US`. Sem esse parâmetro, o terminal mantém o inglês. Consulte [Tradução e cobertura](TRADUCAO.md) para revisar textos e conferir os testes.

## Launcher

O launcher abre em janela e na resolução interna nativa (1×) na primeira execução. As opções 2×, 3× e 4× multiplicam a largura e a altura da imagem renderizada. Em 4× são até 16 vezes mais pixels. Volte a 1× se o jogo engasgar. A opção de tela cheia usa a resolução da área de trabalho. As escolhas são salvas em `launcher.local.json` na pasta de trabalho. F1 no launcher exibe os atalhos padrão.

O modo original produz cerca de 30 imagens novas por segundo em jogo. O cadeado indica que 60 FPS continua indisponível. O launcher mantém o limitador de velocidade ativo. A resolução escolhida no launcher prevalece na próxima partida mesmo se mudar a escala pelo F1 no jogo.

No jogo, abra **F1** para alternar a tela ampla e escolher o nível da sobreposição de desempenho. Em 16:9, a correção mantém a interface reconhecida na área central com as proporções de 4:3. Algumas telas ainda podem precisar de ajustes. As validações e limitações estão no [registro da versão 0.1.3](VALIDACAO-0.1.3.md).

Mantenha **Castaway.exe** junto à pasta `scripts`. Para abrir de outro local, crie um atalho. **Jogar.cmd** continua disponível para iniciar pelo terminal sem passar pelo launcher. A linha de comando aceita, por exemplo, `.\Jogar.cmd -Escala 2 -TelaCheia`. A escolha pelo terminal vale só para essa partida.

O launcher é compilado no final de **Compilar.cmd**. Para reconstruir apenas a interface no Windows x64 com .NET Framework 4.8, feche o launcher e execute na pasta do projeto

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\launcher\build.ps1
```

A [arte original](launcher/ARTE.md) e a interface são incorporadas no executável local. O pacote de código-fonte contém o necessário para compilar o launcher, sem o executável do jogo.

## Desempenho e estabilidade

O [teste da praia até a selva](TRANSICOES.md) registra a correção do cache de texturas, o pré-carregamento em RAM e as medições em janela. A configuração desta máquina reserva aproximadamente 1,05 GiB para os dados da ISO enquanto o jogo está aberto. O primeiro carregamento pode demorar alguns segundos a mais. A ISO continua obrigatória.

Nesta máquina, **Jogar.cmd** usa o perfil Vulkan testado com a Radeon RX 9060 XT. A preferência fica em `work/video.local.json`. Se a inicialização do adaptador Vulkan falhar, o runtime também tenta Direct3D 12. Essa recuperação vale para a seleção do adaptador, sem reinício automático durante uma partida. Outras instalações continuam com a ordem de vídeo original até uma escolha local.

| Ação no PowerShell | Comando |
|---|---|
| Jogar com a configuração local | `.\Jogar.cmd` |
| Usar o perfil anterior uma vez | `.\Jogar.cmd -Video Original` |
| Preferir Vulkan uma vez | `.\Jogar.cmd -Video Vulkan` |
| Ler da ISO diretamente nesta partida | `.\Jogar.cmd -Leitura Iso` |
| Pré-carregar os dados em memória | `.\Jogar.cmd -Leitura Ram` |
| Comparar as leituras da praia até a selva | `.\Testar.cmd -Transicoes` |
| Comparar as duas cenas salvas | `.\Testar.cmd -Desempenho` |

Para voltar ao padrão de forma permanente, edite o campo `profile` de `video.local.json` na pasta de trabalho, trocando `vulkan16` por `original`. O perfil otimizado usa blocos de 16 × 16 pixels em resolução nativa no Vulkan e preserva as texturas até que o espaço precise ser reutilizado. Para desligar a pré-carga, troque `ram` por `iso` no campo `leitura` de `leitura.local.json`. Opções manuais do runtime podem prevalecer. A velocidade da simulação foi mantida.

O [relatório de desempenho](DESEMPENHO.md) descreve o teste, suas limitações e os picos observados logo após restaurar a cena. Se o jogo parar inesperadamente, confira o último arquivo em `saves/SLUS-21664/logs`. A compilação e a execução usam um bloqueio de arquivo para evitar a troca do binário em uso. O arquivo `build.lock` pode permanecer na pasta após o encerramento. O Windows libera o bloqueio ao fechar o processo.

## Gerar o instalador a partir dos fontes

Na raiz do projeto, execute `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\installer\build.ps1`. A saída é `dist\Castaway-Setup.exe`. Para uma nova versão, ajuste `launcher/Version.cs`, gere o instalador e anexe-o a uma versão pública estável com a tag correspondente, como `v0.1.5`. O endereço do repositório fica em `launcher/Updates.cs`.

## Compilar em outra máquina

Use uma pasta de caminho curto, por exemplo `C:\Projetos\CastawayRecomp`. Arraste a ISO sobre **Compilar.cmd**. A primeira execução baixa o código do recompilador, as ferramentas portáteis e as bibliotecas para Windows. O script verifica a imagem por SHA-256 e mantém a configuração de caminho em `castaway.local.json` na pasta de trabalho. Depois, abra **Castaway.exe**. Se mudar a ISO de lugar, selecione o novo arquivo pelo launcher. A validação acontece ao clicar em **Jogar**.

O projeto usa `local-seguro` como pasta de trabalho padrão. Para escolher outra pasta privada em comandos de desenvolvimento, use o mesmo parâmetro `-WorkDir` em cada chamada. Ambientes antigos sem verificação ficam preservados. Prepare uma nova pasta para usar as verificações de integridade. Consulte [Segurança](SECURITY.md).

```powershell
.\Compilar.cmd -Iso "D:\Discos\Castaway.iso"
.\Testar.cmd
.\Jogar.cmd
```

A compilação traduz o código do processador principal para C++ e o compila com Clang. O número padrão de tarefas paralelas se ajusta aos processadores lógicos e à RAM instalada; use `-Jobs N` para definir um valor manualmente. O [ps2-native-recomp](https://github.com/exoteric33/ps2-native-recomp/tree/041bc897304148e6a39578b00655781008d6cdef) fornece o runtime de gráficos, programas vetoriais, áudio, leitura do disco e controle. Antes de compilar, [runtime.py](scripts/runtime.py) verifica os hashes dos arquivos C++ que altera e aplica os ajustes de vídeo, leitura, idioma e encerramento. O runtime pode traduzir código adicional durante a execução em janela. Para incorporar o que foi descoberto, feche o jogo e rode **Compilar.cmd** novamente. A revisão e os hashes estão em [config/SLUS-21664.json](config/SLUS-21664.json).

## Validar o boot

**Testar.cmd** executa 2.400 atualizações de vídeo sem janela. Ele envia Start e três confirmações e cria uma pasta exclusiva em `runs/boot-*` com o log, o relatório JSON e as capturas PNG e PPM. Abra as capturas finais para confirmar o menu. O teste verifica o limite de execução e a presença de pixels de cores distintas. Uma tela parada com texto também pode passar.

Para testar a partida, execute `.\Testar.cmd -Ilha` no PowerShell. O teste cria um cartão descartável, salva uma tripulação, verifica a pasta do jogo no cartão e inicia outro processo para carregá-la. As capturas em `runs/ilha-*/carregar/` permitem conferir o percurso até a coleta de madeira. Se a primeira compilação em outro PC ficar lenta, jogue em janela, feche o jogo e rode `Compilar.cmd` novamente para incorporar os programas vetoriais descobertos.

O teste de janela pode ser executado com `powershell.exe -NoProfile -ExecutionPolicy Bypass -File scripts\castaway.ps1 -Action WindowTest -Frames 300`. Ele cria outro cartão descartável em `runs`. A taxa de atualização do console e a taxa de imagens novas são medidas diferentes.

Consulte [o registro dos testes](TESTES.md) para ver o alcance da validação e as limitações.

## O que manter privado

A ISO, o ELF, o C++ gerado, os programas vetoriais, as capturas, os dumps de RAM, os saves e o executável local devem ficar fora do repositório. O diretório `ps2-native-recomp-main` da pasta de trabalho contém a instalação usada para jogar. A licença e os avisos do recompilador estão nessa instalação. Revise os logs antes de compartilhá-los, pois podem incluir caminhos locais.

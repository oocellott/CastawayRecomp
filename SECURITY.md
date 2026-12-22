# Segurança da instalação

O instalador e o launcher verificam proprietários, permissões e redirecionamentos nas pastas gerenciadas. São aceitos o usuário atual, SYSTEM, Administradores e TrustedInstaller. Pastas compartilhadas com permissão de alteração para outros usuários são recusadas.

O launcher confere os arquivos do pacote com hashes incorporados ao executável. A preparação registra impressões dos arquivos de código da compilação. Ao jogar, os componentes usados na execução são conferidos. Ao preparar novamente, a árvore de compilação é conferida. Um ambiente alterado é preservado em quarentena antes de uma nova preparação.

O compilador portátil também é conferido antes de jogar. O cache de código gerado durante a execução e as entradas descobertas têm uma impressão separada, atualizada após a saída do jogo. A preparação e a execução mantêm um bloqueio exclusivo enquanto usam esse ambiente. Um cache divergente é preservado em quarentena durante a nova preparação.

O modelo protege contra alterações feitas por outros usuários sem privilégios na máquina. Programas executados com a mesma conta ou como administrador podem alterar o launcher e os registros de integridade. Os registros locais não são assinados. Use uma conta comum e obtenha o instalador na página oficial de versões.

As verificações de código da compilação cobrem extensões de executáveis, bibliotecas, scripts, fontes e configurações conhecidas. A revisão do runtime e de seus formatos de dados permanece necessária. A assinatura Authenticode fica para uma versão futura.

## Testes

Compile o instalador de teste com installer/build.ps1 -TestBuild. O teste tests/SecurityTests.ps1 aceita -TestRoot com uma pasta privada descartável e -Installer com o caminho de dist/Setup.Tests.exe. Use -Junction para testar junctions e -InstalledApp com a pasta app produzida pelo teste do instalador para testar adulteração. Os testes deixam suas pastas descartáveis para inspeção.

# Castaway Recomp 0.1.3

Registro da versão 0.1.3 para SLUS-21664. Os recursos foram publicados originalmente como 1.2.2.

## Alterações

- O launcher baixa o instalador oficial da próxima versão, verifica tamanho e SHA-256 e chama a atualização automática. O instalador preserva a pasta de dados e os saves. Releases sem digest válido continuam disponíveis pela página de versões.
- A preparação mostra uma porcentagem por etapa e acompanha os trabalhos do Ninja durante a compilação. A porcentagem geral é uma estimativa ponderada.
- A espera entre quadros usa um temporizador de alta resolução no Windows quando disponível.
- O menu F1 foi traduzido para PT-BR. A opção de desempenho oferece níveis desligado, básico, intermediário e avançado. O nível avançado inclui tempo médio de quadro e percentil 95.
- A tela ampla alterna a constante de projeção da versão americana. A referência para os valores foi o [patch de tela ampla de SLUS-216.64 no OpenPS2Loader](https://github.com/madmodder123/OpenPS2Loader_Widescreen_Cheats/blob/master/SLUS_216.64.cht).
- A correção de HUD preserva as proporções dos elementos reconhecidos em 16:9, incluindo o retrato 3D. O modo 4:3 mantém as coordenadas originais.

## Validação local

- Compilação nativa concluída e porcentagem verificada nos logs.
- Instalador e launcher compilados. A migração da numeração antiga para 0.1.3 preserva os dados e rejeita versões iguais na atualização automática.
- A migração de uma cópia da instalação 1.2.2 foi testada com um save e preferências descartáveis. O launcher 0.1.3 abriu após a troca.
- Sessões de 300 quadros em 4:3 e 16:9 encerradas sem perda de áudio.
- Menu e sobreposição renderizados em teste. Capturas da mesma cena mostram a ampliação do campo de visão em 16:9.
- Capturas curtas em 4:3 e 16:9 foram conferidas na inicialização, na praia, na trilha e no menu de ocupação. A preparação integrada e os testes de aplicação e integridade do ajuste de HUD passaram.
- A transição da praia à selva produziu os mesmos ciclos, leituras e cinco capturas nos dois modos de leitura. O teste sem janela registrou P95 de 119,35 ms com leitura da ISO e 119,56 ms com pré-carga em RAM. Esses números incluem o custo do teste e não demonstram ganho de fluidez na janela.

## Verificações pendentes

- A correção identifica elementos de interface por estado gráfico. Outras telas da campanha ainda podem exigir ajustes específicos.
- A interação visual do F1 e as leituras reais de GPU no overlay ainda precisam de validação dentro do jogo. A captura visual interativa falhou ao selecionar a janela de teste.
- A estabilidade de frametime em jogo precisa de medição comparativa com a versão anterior em cenas representativas.
- O download de uma versão futura pelo GitHub ainda depende de uma release oficial com o instalador e seu digest SHA-256. O fluxo completo pela internet permanece sem teste de uma nova release.

O instalador não inclui a ISO. O usuário deve fornecer sua própria cópia compatível.

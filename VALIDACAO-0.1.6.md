# Castaway Recomp 0.1.6 — build local

Esta versão foi compilada localmente para testes. Ela não foi publicada no GitHub.

## Tradução

- A planilha da terceira ilha reúne 156 registros. Todos têm texto PT-BR associado ao ID na tabela ativa, sem campos vazios ou divergências entre a planilha e o JSON.
- Foram ligados à tabela ativa 12 textos que já estavam na planilha, mas faltavam no JSON: rótulos de áreas, o trono do Rei Lhama e o aviso de descoberta da ilha.
- A varredura final acrescentou duas descrições do mapa do tesouro (`0:1821` e `0:3076`) e o aviso de desbloqueio do diário de Barba Barba (`0:7473`), que já estavam traduzidos no JSON. Também traduziu a mensagem compartilhada sobre o Capitão Bigodes (`0:8723`), que estava apenas em português de Portugal na ISO.
- A tradução do diálogo compartilhado sobre lhamas (`0:8728`) e o alinhamento das variantes de nomes de áreas também estão incluídos.
- A busca focada em locais, objetivos, diário, lhamas, hieróglifos, tesouro e canoa não encontrou outros textos jogáveis sem tradução dentro do escopo revisado.

## Pendências

- Dezoito registros cuja coluna portuguesa da ISO está marcada como TEMP receberam tradução PT-BR; a presença deles no jogo ainda não foi confirmada.
- A terceira ilha ainda precisa de validação visual em jogo. A comparação de painéis e texturas em 1×, 2× e 3× continua pendente.
- Esta versão não altera o bloqueio atual do modo 60 FPS. A investigação técnica está registrada em [PLANO-60FPS.md](PLANO-60FPS.md).

## Artefatos locais

O pacote de idioma PT-BR foi regenerado com a ISO compatível fornecida pelo usuário. A compilação do executável nativo, do launcher e do instalador terminou; o launcher informa a versão `0.1.6.0`. A compilação nativa executou a exploração de inicialização prevista pelo projeto. A verificação de idioma passou; a suíte completa não foi executada. Os artefatos ficam em `local-seguro/ps2-native-recomp-main/build/native-castaway/ps2run.exe`, `Castaway.exe` e `dist/Castaway-Setup.exe`. A ISO, os saves e os estados rápidos não fazem parte do projeto.

## Revisão PT-BR e triagem do céu

A varredura percorreu as 16.255 posições do pacote. Depois da revisão das 501 posições residuais, o catálogo local adapta 10.345 entradas e mantém 182 nomes, identificadores, controles e formatos sem adaptação. Foram traduzidos rótulos de depuração e instruções internas, convertidos marcadores `TEMP` em indicações provisórias em português e adaptados nomes de raças e textos descritivos que ainda estavam em inglês. As sete entradas antes classificadas como texto original sem adaptação agora têm redação PT-BR ou indicação provisória. A lista atual está em [revisao-final.json](idiomas/revisao-final.json); esses 182 itens não são 182 frases pendentes.

Os campos `TEMP` da ISO não continham descrições recuperáveis; “Texto provisório” identifica essa ausência e não substitui o conteúdo original. Parte dos registros é compartilhada com outros jogos e pode não aparecer em Castaway. A tradução passou pela validação automática do locale e o launcher local foi recompilado com os arquivos atualizados, mantendo a versão 0.1.6. A revisão visual dessas novas etiquetas em jogo ainda não foi feita.

Também foram corrigidas a ação “Usar Papel Higiênico” (`0:7220`), a mensagem de `0:8726`, a frase do portal (`0:8649`) e “Diretores”/“Sênior” nos créditos (`3:1125`). A frase dos hieróglifos (`3:2021`) foi ajustada para “guerra contra os extraterrestres”. Os marcadores de controle continuam iguais aos do original.

A captura noturna mostra nuvens ou manchas irregulares no céu em 3×, mas não permite distinguir arte original de defeito de renderização. A inspeção do runtime não revelou um ajuste específico para o céu. Uma tentativa com cópia do cartão encerrou na inicialização gráfica sem gerar quadro; o cartão original ficou intacto. Nenhum shader foi alterado, e a comparação do mesmo cenário em 1×, 2× e 3× continua pendente.

## Verificação final local

- `tests/test_locale.py` passou para PT-PT e PT-BR, conferindo 16.255 posições em cada variante e 10.345 adaptações PT-BR.
- Os testes de integridade do runtime, interface e HUD passaram contra uma cópia limpa da revisão fixada.
- O teste automatizado do launcher passou e capturou a interface; a versão mostrada foi `v0.1.6`, PT-BR estava selecionado e 60 FPS continuava bloqueado.
- O teste do instalador passou no Windows PowerShell 5.1. O launcher e `Castaway-Setup.exe` foram gerados com versão `0.1.6.0`.
- Um boot localizado de 2.400 atualizações passou com cartão descartável e chegou ao menu. A captura final mostrou “Créditos”, “Continuar” e “Novo jogo” em português.

Esta rodada confirma os caminhos automatizados de tradução, inicialização, launcher e instalação; não substitui uma partida completa. O artefato do céu noturno em 3× e a revisão visual integral da campanha continuam sem solução/validação. Os arquivos experimentais de 60 FPS permanecem fora do escopo da 0.1.6.

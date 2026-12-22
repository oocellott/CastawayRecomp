# Validação local da versão 1.2.1

## Resultado

O fluxo passou no Windows usado para os testes, com a ISO USA/Canada SLUS_216.64. O instalador local tem SHA-256
`7DD93CA36722CE044F7B553D030D316CFC794262F77E6E5AD229EAB280944F80`.

## Verificações realizadas

- Instalação isolada com o conteúdo do instalador final, preparação limpa, download das ferramentas, compilação e abertura gráfica.
- Launcher testado com a interface automatizada e uma sessão gráfica de 150 quadros. O processo termina antes da liberação do bloqueio e da atualização da impressão do cache.
- Instalação e atualização isoladas no disco G, com preservação de um cartão de teste.
- Rejeição de alterações no executável, no compilador, no cache gerado e nos arquivos do launcher. Verificação de permissões e junctions com arquivos-canário.
- Roteiro da ilha com 6.400 atualizações por etapa. O cartão foi salvo e recarregado, e as capturas apresentaram variação visual.
- Transição da trilha com leitura direta e em RAM. Os ciclos, o volume lido e as cinco capturas coincidiram. As 494 leituras foram atendidas pela RAM no segundo teste.
- PT-PT e PT-BR passaram pelas verificações estruturais de 16.255 posições. Foram registradas 9.789 adaptações para PT-BR. A tela inicial em PT-BR foi inspecionada visualmente.

## Limites

O instalador foi exercitado por uma versão de teste que isola o registro e os atalhos do perfil real. O conteúdo extraído do instalador final foi conferido por SHA-256. O teste gráfico automatizado usa uma compilação de teste do launcher com a mesma implementação da interface.

A revisão registra 502 posições mantidas no original, incluindo nomes, identificadores, sentinelas e marcadores provisórios. Oito estão classificadas como `original_nao_adaptado` em `idiomas/revisao-final.json`. A conferência estrutural não garante revisão linguística ou visual de toda a campanha.

Os testes cobrem os trechos executados nesta máquina. A campanha inteira, outras configurações de hardware e 60 FPS constantes permanecem sem validação abrangente. A assinatura digital continua adiada. Processos da mesma conta ou administradores podem alterar os registros locais, conforme explicado em `SECURITY.md`.

Nenhuma publicação foi feita durante esta validação.

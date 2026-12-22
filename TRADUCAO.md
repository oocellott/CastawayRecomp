# Português no Castaway Recomp

## Jogar em português

Abra **Castaway.exe** e escolha o idioma antes de clicar em **Jogar**. O launcher lembra a seleção. A opção inicial é **PT-BR**. Quem já configurou a tela e a resolução conserva essas escolhas.

| Opção | O que aparece no jogo |
|---|---|
| PT-BR | Textos em português com adaptações brasileiras e traduções para algumas lacunas. Ainda há trechos em português europeu e em inglês. |
| PT-PT | Textos em português encontrados na própria ISO USA/Canada, com inglês onde a tradução falta ou apresenta problemas conhecidos. |
| Inglês | Textos americanos originais. Desativa as substituições. |

A edição usada é a **SLUS_216.64**. Não foi preciso usar outro disco. A edição europeia não foi testada e tem outro perfil. O trabalho cobre o texto das seis tabelas identificadas no disco americano. Áudio, vídeos e palavras incorporadas a imagens ficam como no original.

**Para mudar de idioma em uma partida em andamento**, salve no cartão pelo menu do jogo. Saia, selecione o novo idioma e carregue a partida pelo cartão. Estados rápidos de F5/F8 podem restaurar os textos que estavam na memória quando foram criados. Evite começar um novo jogo para testar o idioma se desejar manter a partida atual.

## O que a ISO contém

Apenas ajustar o idioma do PS2 para português manteve o título em inglês. A análise de `DATA/QUICKDAT.ARC` encontrou uma coluna de português dentro da edição americana. Ela tem lacunas. Das 16.255 posições distribuídas por seis grupos, 2.912 já estão vazias no original. A classificação abaixo cobre as outras 13.343.

| Português da ISO comparado ao original | Entradas |
|---|---:|
| Texto diferente do inglês, com controles compatíveis | 5.365 |
| Texto idêntico, incluindo nomes e rótulos internos | 500 |
| Sem texto | 5.433 |
| Provisório ou marcado como ausente | 2.043 |
| Marcadores de controle incompatíveis | 2 |
| **Total com original preenchido** | **13.343** |

A versão **PT-PT** usa o original em 7.478 lacunas. Na versão **PT-BR**, 9.890 entradas foram adaptadas. Há 502 posições que ainda usam o original. A maioria contém nomes, marcadores provisórios, sentinelas ou mensagens internas. Oito textos continuam sem adaptação. Outros textos idênticos ao original também podem estar em inglês.

O arquivo [revisao-final.json](idiomas/revisao-final.json) registra por posição os motivos para manter o original. A contagem inclui recursos compartilhados e repetições. Ela não comprova a tradução integral da campanha.

Esses números contam posições, inclusive repetições, mensagens de desenvolvimento, nomes próprios, itens de outros jogos e instruções de outras plataformas. Não é possível deduzir uma porcentagem de cobertura da campanha por essa contagem. O critério de comparação não detecta todos os textos incompletos nem todas as frases em inglês.

## Revisão e testes

### Segunda ilha

A revisão contextual percorreu os objetivos de exploração, os diários de Barba Barba e de Moneywell, os avisos de descoberta e os textos relacionados a cultivo, galinhas, chimpanzés e canoas. Foram alinhados os nomes de penhascos, arbustos e túnel com os locais do mapa. A mensagem ao pegar uma galinha recuperou a escolha entre comida e amiga.

Os testes verificam as tabelas, os marcadores e os textos selecionados. A passagem visual por todas as áreas e interações da segunda ilha ainda precisa ser concluída. A correção de interface permanece protegida pelo teste de regressão.

### Rodada de revisão contextual

Esta rodada revisou mensagens de salvamento, rótulos da interface, nomes de fogueiras, instruções do tutorial, objetivos e diários das ilhas. Foram corrigidos também termos de controles de outras plataformas e inconsistências de gênero e de sobrenomes.

A validação automática conferiu as 16.255 posições das duas variantes e os marcadores das substituições. A inicialização em PT-BR exibiu o menu e a execução com cartão descartável chegou às telas de salvamento. A etapa seguinte do teste de carregamento excedeu o tempo limite de 45 segundos. A revisão visual dos textos alterados em todas as áreas da campanha continua pendente. As tabelas incluem posições vazias, recursos internos e textos de outras plataformas, portanto a contagem de adaptações não representa uma porcentagem de conclusão da campanha.

### Verificação da trilha e da selva

Com o pacote de PT-BR carregado desde a inicialização, o roteiro de teste chegou à praia, percorreu a trilha e exibiu a conclusão da exploração da selva. Foram conferidos visualmente o aviso de conclusão e o rótulo “Ir para: Primeira Praia”. A tentativa de seguir pelo interior atingiu o limite de tempo antes de confirmar outra região.

A comparação com o original também corrigiu avisos de espaço nos cartões, rótulos com pontuação indevida, mensagens de desbloqueio e um texto sobre os requisitos de promoção. Essas últimas alterações passaram pela validação das tabelas e ainda aguardam conferência visual nas respectivas telas.

A primeira rodada visual com inicialização em PT-BR conferiu o título, o menu, a seleção de cartão, a criação da tripulação, o salvamento e as dicas da praia. As capturas examinadas mostram textos legíveis e os ícones de controle nos avisos. A descrição de profissão possui rolagem. A rodada usou um cartão descartável.

Foram ajustados 26 rótulos de destino para “Ir para:”. A alteração passou na validação das tabelas. A confirmação visual desses rótulos com a versão atual ainda está pendente. Estados rápidos podem restaurar textos antigos da memória. Para validar uma alteração, inicialize com a tradução atual e alcance a tela novamente.

As próximas verificações devem percorrer ações, fabricação, objetivos, diários e viagens nas demais áreas. A cobertura visual ainda é parcial.

A revisão complementar adaptou rótulos internos legíveis e mensagens provisórias. Esses rótulos não substituem o conteúdo ausente. As 502 posições preservadas estão registradas em [revisao-final.json](idiomas/revisao-final.json). A próxima etapa é conferir as telas da campanha em jogo.

A rodada final revisou rótulos de catálogo, textos de objetivos, mensagens, nomes de locais e menus. Foram preenchidas 2.396 das 3.002 lacunas da rodada anterior. O registro de revisão conserva as exceções e distingue os textos ainda sem adaptação. A revisão visual de todas as telas da campanha continua pendente.

A rodada seguinte acrescentou traduções de menus de ações, mensagens, objetivos e desejos. Também revisou descrições de objetos, cargos e perfis nas tabelas compartilhadas. Muitos desses recursos pertencem a outros jogos da série e podem não aparecer em Castaway. As tabelas passaram pela validação automática e o menu foi conferido em uma inicialização curta. A revisão visual dos novos textos em suas telas ainda está pendente.

A rodada ampliada revisou nomes de receitas, descrições de alimentos, mensagens repetidas, objetivos e desejos sociais, de carreira e de habilidades. Foram corrigidas também algumas descrições de objetivos e termos inconsistentes. Parte desses textos pertence a recursos genéricos da edição. A validação das tabelas e uma inicialização curta passaram. A revisão visual desta rodada em todas as telas da campanha continua pendente.

A rodada seguinte revisou mensagens de objetivos, transporte, criação de Sims, controles de construção e textos de desejos. Traduções foram reaproveitadas em entradas com o mesmo texto após remover indicações provisórias e normalizar espaços, quando os marcadores coincidiram. Parte dos desejos pertence a recursos genéricos da edição. A inicialização curta e a validação das tabelas passaram. A revisão visual desses novos textos em suas telas ainda está pendente.

A rodada mais recente acrescentou a revisão de objetos, móveis, abrigos, materiais, roupas, revestimentos e textos da criação de refeições. Foram adaptadas também mensagens de salvamento. Parte dessas entradas pertence a catálogos e recursos genéricos da edição. A inicialização curta carregou os seis blocos e exibiu o menu em PT-BR. A leitura visual dos novos textos em seus respectivos contextos ainda está pendente.

A revisão local inclui dicas de sobrevivência antes marcadas como provisórias, mensagens de objetivos, planos e necessidades das ilhas posteriores, além de descrições de roupas, abrigos, fogueiras e materiais de fabricação. O lote passou pela validação de marcadores e tamanho das tabelas. Uma inicialização curta confirmou o carregamento dos seis blocos e a exibição do menu em PT-BR. As novas descrições ainda precisam de conferência em jogo. A revisão visual da campanha cobre a chegada à selva.

A revisão da selva conferiu a mensagem de conclusão da exploração e a interação de viagem. O texto de destino agora usa “Ir para:”. Foram ajustadas também mensagens de objetivos e ferramentas da ilha. A chegada à selva e a janela de conclusão foram verificadas em execução com cartão descartável. Os textos das ilhas posteriores ainda precisam de revisão em jogo.

A revisão visual avançou até a Praia do Píer. Foram observados o novo livro, a necessidade de ambiente, a ação de inspeção e o plano da jangada. O texto da necessidade ultrapassava a janela e o título de requisitos invadia a coluna vizinha. Os textos foram encurtados e a grafia de “Inspecionar” foi adaptada. Essas correções passaram pela validação das tabelas e ainda precisam de confirmação visual em uma inicialização limpa. Os estados usados na revisão mantinham textos anteriores na memória.

Também foram revisadas as mensagens de conclusão de objetivos relacionadas à agricultura e aos objetivos da terceira ilha. A leitura dos diários e das mensagens de chegada dessas ilhas em jogo permanece pendente.

A primeira revisão priorizou menus, mensagens do cartão de memória, criação da tripulação, profissões, ações, inventário, tutorial, objetivos e diários das ilhas. A adaptação combina um glossário com substituições específicas para cada contexto. Os textos mais longos, especialmente os diários e as mensagens das outras ilhas, ainda precisam de leitura dentro do jogo.

- O teste do launcher percorreu os três idiomas, conferiu a gravação da preferência e iniciou o jogo em PT-BR com um cartão separado. A janela voltou ao launcher após 150 atualizações.
- Três inicializações curtas mostraram as respectivas instruções de START em inglês, português de Portugal e português do Brasil.
- Em PT-BR, as verificações visuais passaram pelo menu, criação de Sim, salvamento e leitura do cartão de teste, chegada à praia, tutorial, objetivos e coleta de madeira. Uma partida de teste anterior à tradução também carregou. Houve testes com leitura direta e com pré-carregamento em RAM.
- A verificação automática leu as 16.255 posições em cada variante, conferiu endereços, terminadores, marcadores e substituições. Testou também a rejeição de dados incompletos, marcadores perdidos e texto maior que o espaço disponível.

### Segunda ilha

A travessia de jangada foi concluída em um teste com cartão descartável. Foram conferidos o aviso de chegada, a descoberta do novo livro e a aba do diário de Barba Barba em Objetivos. O diário permite rolagem e os objetivos de exploração aparecem em português.

A revisão local ajustou uma frase do diário e encurtou rótulos de habilidade e materiais que ocupavam espaço demais nos menus de teste. As tabelas passaram pela validação automática. A confirmação visual desses rótulos e da frase revisada exige reiniciar o jogo com o pacote atualizado. A exploração visual do interior da segunda ilha continua pendente.

A rodada seguinte percorreu a vegetação da Ilha do Avião. A ação “Identificar”, o nome “Arbusto Desconhecido” e a legenda do mapa foram vistos em jogo. A legenda exibiu “Terreno da casa inativo”, “Terreno da casa ativo” e “Local atual”.

Foram ajustados o rótulo do arbusto, a frase sobre os janotas no diário de Barba Barba, a mensagem sobre o seletor de Sims e o trecho da visita de Edith. A validação automática conferiu 16.255 posições por idioma. As capturas usaram estados com textos já carregados, portanto a aparência das novas redações ainda precisa ser conferida após reiniciar o jogo. A entrada na caverna e os objetivos do interior permanecem pendentes.

Nesta rodada, os nomes da Selva da Rocha do Crânio, das Planícies do Rio Oeste e Leste e da Enseada dos Piratas foram padronizados nas entradas de localização. O objetivo das planícies e seu aviso de conclusão passaram a usar o plural. Também foram revisadas duas passagens dos diários da terceira ilha. Os testes automáticos passaram. A aparência dos novos nomes e dos diários ainda precisa de conferência em jogo.

A auditoria desta rodada gerou novamente os textos efetivos e identificou ocorrências de português europeu e conteúdo provisório. Foram revisadas também uma descrição de cama, a descrição de uma comida especial e passagens dos diários da terceira ilha. Algumas tabelas são compartilhadas com outros jogos da série. A presença de uma entrada nessas tabelas não confirma sua exibição em Castaway.

### Revisão ampliada de descrições

Esta rodada revisou 115 posições, incluindo rótulos de alimentos e descrições de roupas, abrigos, móveis, plantas e objetos. Descrições idênticas receberam a mesma redação quando aplicável. As tabelas também contêm recursos compartilhados com outros jogos, cuja presença em Castaway ainda precisa ser confirmada.

A montagem local e os testes das duas variantes de português verificam os marcadores e os limites de espaço. As novas redações ainda aguardam conferência visual nas respectivas telas.

### Tutorial e interface de construção

Foram revisadas instruções de câmera, avanço rápido, descanso e fogueira, além de rótulos do modo de construção. Os testes conferem os códigos dos botões e o espaço nas tabelas. O diálogo de salvamento foi inspecionado em 1×, 2× e 3× conforme [a validação de texturas](VALIDACAO-TEXTURAS.md).

## Como revisar uma frase

Edite [idiomas/pt-BR.json](idiomas/pt-BR.json) em UTF-8. As chaves de `entradas` usam o grupo e a posição, ambos contados a partir de zero. Por exemplo, `3:1617` corresponde ao pedido de START. Uma entrada específica tem prioridade sobre o glossário `palavras`. Prefira uma entrada específica se o sentido ou o gênero gramatical depender do contexto.

Preserve códigos de botão como `<BUTTON_04>`, variáveis como `<#>` e códigos de formatação. Um sublinhado pode manter palavras juntas no jogo. Use quebras de linha curtas e confira o resultado na janela. Para revisar uma frase, registre a tela, o trecho anterior e a ação que a exibiu.

O projeto lê as tabelas da ISO a cada início em português, verifica a versão do arquivo e monta os blocos locais em `idiomas/` **dentro da pasta de trabalho**. O arquivo `pt-BR.json` dessa pasta de trabalho é um relatório gerado. O campo `grupos[].revisar` lista os índices que ainda usam o original por lacuna. Ao adaptar uma posição registrada em `revisao-final.json`, remova também seu registro de original mantido. Feche e reabra o jogo para aplicar alterações de texto.

Os arquivos locais `pt-BR.bin` e `pt-PT.bin` contêm textos derivados do disco e ficam fora do pacote de código. O leitor aplica apenas os seis intervalos de texto durante a leitura. Nenhuma alteração é gravada na ISO. Uma instalação com o runtime anterior ao suporte a idiomas precisa executar `Compilar.cmd` uma vez.

## Repetir as verificações

Na pasta do projeto, o teste de inicialização usa um cartão descartável e gera capturas em `runs/boot-*`. Para inspecionar o título nas três variantes, altere o argumento de idioma.

```powershell
.\Testar.cmd -Idioma pt-BR -Frames 941
.\Testar.cmd -Idioma pt-PT -Frames 941
.\Testar.cmd -Idioma en-US -Frames 941
```

Para verificar as tabelas sem rodar o jogo, a instalação atual usa os caminhos abaixo. Se a instalação foi feita em uma pasta independente, troque `..\..\work` por `.\local`.

```powershell
$work = Resolve-Path ..\..\work
$iso = (Get-Content "$work\castaway.local.json" -Raw | ConvertFrom-Json).iso
& "$work\ps2-native-recomp-main\tools\portable\python\python.exe" -I -X utf8 tests\test_locale.py $iso
```

Os roteiros de desempenho e transições usam estados de referência em inglês. Escolha o teste de inicialização para conferir o idioma desde o começo.

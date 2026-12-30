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

A versão **PT-PT** usa o original em 7.478 lacunas. Na versão **PT-BR**, 10.345 entradas foram adaptadas. Restam 182 posições preservadas como nomes próprios ou de raças, identificadores, variáveis e códigos de formato ou controle. As sete entradas de texto que estavam sem adaptação receberam texto PT-BR ou uma indicação provisória em português.

O arquivo [revisao-final.json](idiomas/revisao-final.json) registra por posição os motivos para manter o original. A contagem inclui recursos compartilhados e repetições. Ela não comprova a tradução integral da campanha.

### Revisão de grafia e vocabulário PT-BR — 0.1.6 local

A busca percorreu as 16.255 posições dos seis grupos do pacote gerado e conferiu grafias europeias recorrentes, incluindo hífen e acentuação. Foram corrigidos “Usar Papel Higiênico” (`0:7220`) e o bilhete (`0:8726`), que agora usa “paraquedas”, “garotos” e “Ponto” no lugar dos marcadores ingleses “Stop”. O texto interno `0:8649` foi reescrito em PT-BR; os créditos (`3:1125`) agora usam “Diretores” e “Sênior”. A frase da história dos hieróglifos (`3:2021`) foi ajustada para “guerra contra os extraterrestres”. O texto da espada de Barba Barba (`0:5125`), já traduzido no catálogo, foi retirado da lista de lacunas mantidas.

A varredura não encontrou outro caso das grafias PT-PT incluídas nessa lista nos textos localizados. Esta checagem lexical não substitui a revisão contextual e visual da campanha.

### Revisão das 501 posições residuais — local

Das 501 posições que ainda usavam o texto original, 319 tinham texto de depuração, rótulo provisório ou descrição aproveitável. Foram adaptadas entradas de depuração e instruções internas, os marcadores `TEMP` passaram a usar rótulos provisórios em português, e a descrição da lança de bambu e o nome da missão de armas biológicas foram traduzidos. “Samoyed” virou “Samoieda” e “Bichon Frise” virou “Bichon Frisé”.

As 182 posições restantes são nomes próprios e nomes internacionais de raças (131), textos idênticos usados como nomes ou rótulos (19), identificadores e variáveis (17), nomes ou controles (7), formatos numéricos (4) e códigos de controle (4). Não são 182 frases em inglês que ainda faltem traduzir. Nos campos em que a ISO só trazia `TEMP`, o texto agora informa que é provisório; a tradução não recupera conteúdo que não existe na fonte. Vários registros vêm de recursos compartilhados com outros jogos e podem não aparecer em Castaway.

Esses números contam posições, inclusive repetições, mensagens de desenvolvimento, nomes próprios, itens de outros jogos e instruções de outras plataformas. Não é possível deduzir uma porcentagem de cobertura da campanha por essa contagem. O critério de comparação não detecta todos os textos incompletos nem todas as frases em inglês.

## Revisão e testes

### Segunda ilha

Na revisão local da Selva do Avião, foram ajustados os nomes da bancada de madeira de lei, do rádio, da argila, do sisal e dos cipós, além das ações de coleta. Os textos de junco e suas descrições também foram padronizados. A validação automática conferiu as 16.255 posições de cada variante e os marcadores de controle.

Os testes percorreram a vegetação e observaram ações de coleta. Uma nova execução com o cartão de teste confirmou “Árvore de ti” e “Pegar folhas de ti” na mesma tela. Também foram observados “Pegar pepinos” e o mapa da ilha. A captura da árvore não apresentou os artefatos de interface observados anteriormente.

Estados rápidos podem conservar textos antigos na memória. A confirmação visual de cada redação exige carregar um cartão em uma nova execução. A transição para a Caverna Escura e a cobertura de todas as interações da segunda ilha continuam em revisão.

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

A revisão complementar adaptou rótulos internos legíveis e mensagens provisórias. Esses rótulos não substituem o conteúdo ausente. As 182 posições preservadas estão registradas em [revisao-final.json](idiomas/revisao-final.json). A próxima etapa é conferir as telas da campanha em jogo.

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

### Caverna Escura e recursos da segunda ilha

A entrada na Caverna Escura e a mensagem de descoberta foram observadas em jogo. Também foram vistos o comando de inspeção da Porta Antiga e a opção de colocar uma pedra no inventário.

A revisão local ajustou os textos das estátuas reais, dos hieróglifos, do mamoeiro e de ações de coleta. Foram corrigidos nomes de recursos e a ação de construir a ponte. O texto de conclusão dos hieróglifos voltou a mencionar a guerra contra os extraterrestres, presente no original.

As novas tabelas passaram pela validação automática e por uma inicialização limpa. A interface de inventário também foi conferida em uma cópia de teste de um estado rápido com as tabelas atualizadas. Estados rápidos comuns podem conservar textos anteriores.

A leitura visual das novas frases em seus respectivos contextos continuava pendente ao fim daquela rodada. O avanço posterior está registrado abaixo.

### Passagem íngreme e travessias

A Passagem Íngreme foi localizada na Caverna Escura. O comando Explorar e o aviso de energia insuficiente apareceram em jogo. Após descansar com o colchonete, a personagem abriu a passagem e chegou à Selva da Rocha do Crânio.

Foram revisados o nome da passagem do cânion, os comandos de construção e continuação de canoa, catamarã e jangada, o comando de atravessar o abismo e o aviso de descoberta de um pedaço do mapa do tesouro. Essas redações passaram pela montagem e pela verificação automática das tabelas. A conferência visual de cada uma ainda depende de alcançar a interação correspondente.

### Travessia e exploração da segunda ilha

Com a tradução atual em uma cópia de teste, foi possível descansar na Praia Oeste, retornar à Caverna Escura e atravessar a Passagem Íngreme. Na Selva da Rocha do Crânio foram vistos o comando “Identificar”, o nome “Árvore Desconhecida” e a ação “Pegar folhas de ti”. A coleta foi executada.

A chegada às Planícies do Rio Oeste foi confirmada pela transição, pelo aviso de descoberta e pelo novo livro. Naquele registro, a chegada às Planícies do Rio Leste, à Selva do Rio Sul e à Praia Leste ainda estava pendente. A seção de validação da Leste abaixo documenta a chegada posterior e as capturas adicionais. Estados rápidos podem preservar nomes antigos de objetos, por isso os nomes novos foram conferidos após carregar pelo cartão.

A comparação visual dos painéis amostrados está em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md).

A revisão de nomes desta rodada está registrada em [VALIDACAO-ITENS.md](VALIDACAO-ITENS.md). O avanço visual na Oeste está registrado abaixo e em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md).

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

### Chegada às Planícies do Rio Oeste

A passagem da Selva da Rocha do Crânio levou à mensagem de descoberta das planícies e à notificação do Manual de sobrevivência 2. O mapa identificou a área como Planícies do Rio Oeste. Foram observados nomes e ações de coleta na vegetação.

A travessia para as Planícies do Rio Leste foi confirmada pelo mapa. Foram observados rótulos de passagem, algodão, trigo e planta desconhecida. A comparação dos recortes em 1×, 2× e 3× e a revisão textual estão registradas em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md) e [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv). A cobertura visual de todas as interações ainda exige confirmação. Os testes usaram cartões descartáveis e a tradução local.


### Complemento de validação da Leste

A partir do mapa da Ilha do Avião, a seleção “Planícies do Rio Leste” foi confirmada e a viagem reproduzida. A área de chegada foi examinada em oito direções e em rotas cardeais mais longas. Os caminhos longos ao norte, oeste e leste não revelaram outros painéis. Ao sul, foi visto o comando “Atravessar o abismo” para a “Passagem do cânion”. Também foi observado o “Arbusto de Algodão”. O mapa confirmou depois que a Passagem do cânion retorna às Planícies do Rio Oeste. Os nomes de trigo e planta desconhecida foram observados junto às ações correspondentes.

Os recortes de trigo e planta desconhecida em 1×, 2× e 3× não mostraram as linhas quebradas relatadas antes. A tradução local não reintroduziu esses artefatos nos rótulos testados. O mapa também exibiu as legendas das quatro regiões da Ilha do Avião, enquanto “Praia do Píer” foi conferida no menu de viagem em 1×, 2× e 3×.

A tabela [VALIDACAO-LESTE.csv](VALIDACAO-LESTE.csv) separa os textos vistos em captura dos registros revisados apenas na tabela. Isso fecha a varredura do ponto de chegada e das saídas identificadas, mas não equivale a testar visualmente cada recurso listado. Naquele momento, o avanço ainda estava apenas local.

### Praia Oeste e Planícies do Rio Oeste — versão 0.1.5

Com uma partida carregada pelo cartão e o pacote atual, a viagem para a Praia Oeste foi reproduzida pelo mapa. A interação de um coqueiro mostrou “Pegar Folhas de Palmeira”, “Pegar Cocos” e “Coqueiro”. O painel passou pela comparação em 1×, 2× e 3× sem as linhas quebradas anteriores.

A travessia para o outro lado da Passagem do cânion foi repetida. Uma rota oeste longa percorreu a clareira florestada; norte, sul e leste ficam junto à borda da cachoeira no ponto testado. O mapa mostrou a Ilha do Avião e também permitiu alternar para a Ilha do Naufrágio.

A captura “Pegar Relva” da costa veio de um estado rápido antigo. A tabela atual usa “Colher grama”, vista nas Planícies do Rio Oeste. Veja [VALIDACAO-0.1.5.md](VALIDACAO-0.1.5.md) para o registro da rodada publicada e a seção abaixo para a revisão da rota.

### Continuação local com o pacote PT-BR atual

Os roteiros antigos da segunda ilha substituíam o pacote indicado pelo projeto por uma tabela PT-BR anterior. As capturas novas desta continuação usam o pacote gerado de `idiomas/pt-BR.json` e registram a confirmação de localização no log da execução.

Uma partida de teste selecionou a Praia Oeste no mapa da Ilha do Avião e percorreu a trilha. A redação anterior da flor amarela foi capturada em 1×, 2× e 3×. A revisão da rota mostrou o rótulo “Selva do Avião”, a tela de carregamento e a entrada na selva. O caminho no sentido oposto levou à jangada para a Praia do Píer. O diário ainda mostrava “Encontrar a outra praia” em aberto. A validação da chegada posterior está registrada abaixo.

Com o mesmo pacote atual, “Planta Desconhecida” / “Identificar”, “Pé de Trigo” / “Pegar Trigo” e “Arbusto de Algodão” / “Pegar Algodão” foram conferidos nas Planícies do Rio Leste. Os três painéis foram comparados em 1×, 2× e 3×; os textos estão em PT-BR e os recortes não mostram as linhas quebradas anteriores. Nas Planícies do Rio Oeste, “Árvore Desconhecida”, “Grama” e “Colher grama” também foram vistos com o pacote atual.

### Revisão dos recursos e objetivos da Ilha do Avião

As quatro cores de hibisco receberam a mesma convenção. O nome da flor acompanha o da planta, como em “Flor de hibisco amarelo”. No Manual de sobrevivência 2, os objetivos passaram a “Fazer um plantio” e “Colher o que plantou”. As duas frases do manual e a flor amarela foram vistas em jogo após carregar pelo cartão. As outras três cores foram conferidas na tabela.

Os 173 registros que a [planilha da Leste](VALIDACAO-LESTE.csv) tinha à época e os 115 registros de [VALIDACAO-PLANICIES.csv](VALIDACAO-PLANICIES.csv) foram comparados com o pacote montado. A rodada acrescentou 16 associações a capturas de grama, coqueiro, pessegueiro e milho. Uma mesma redação pode corresponder a vários IDs ou aparecer em outra área da ilha.

Nas Planícies do Rio Oeste, o contorno pela clareira mostrou “Pé de Milho” e “Pegar Milho”. As aproximações ao marcador de passagem junto à borda da clareira não mostraram rótulo de destino e não produziram transição.

As comparações de escala e o teste do diálogo de salvamento estão em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md).

### Chegada confirmada à Praia Leste

O mapa identifica as Planícies do Rio Oeste como local atual após a travessia do cânion. A clareira e o milho dos registros anteriores pertencem às Planícies do Rio Oeste.

Nas Planícies do Rio Leste, o acesso direto à praia foi localizado na subida estreita entre as palmeiras. A travessia mostrou o nome do destino, o carregamento e o aviso “Você explorou a segunda ilha!”. O diário marcou “Encontrar a outra praia” como concluído. A mesma marca foi conferida após salvar na praia e reiniciar pelo cartão de teste. O livro também carregou as redações atuais dos objetivos de plantio e colheita.

Na Praia Leste foram vistos toranjeira, mamoeiro, pedra, concha, canteiro de melancias, cipós, mamão, mensagem engarrafada e píer antigo. A coleta de toranja foi executada e mostrou a quantidade obtida. A inspeção do píer exibiu os objetivos do vulcão e liberou o plano de canoa. A opção “Construir canoa” abriu a ficha com os materiais e requisitos.

A ligação entre a Selva do Rio Sul e a Praia Leste foi percorrida nos dois sentidos. Pela praia, siga pelo trecho de areia além do píer antigo e pegue a trilha entre o tronco com cipós e a rocha. Na selva, a descida estreita no sentido oposto leva ao marcador “Praia Leste” e desemboca junto aos cipós da praia. Perto da saída da selva, “Identificar” revelou a ação “Pegar Arroz” e foi possível colher o recurso.

As capturas da trilha, do aviso de descoberta, do diário e das interações estão em `work/ilha2-saida-270/`. As comparações de escala estão em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md).

### Auditoria textual final da segunda ilha

O catálogo atual das planilhas de recursos contém 292 linhas e 189 IDs únicos. A comparação com a ISO e o pacote PT-BR confirmou todas as origens e traduções; nenhum ID do catálogo permanece na lista de lacunas, os marcadores de texto foram preservados e não foram encontrados os termos PT-PT verificados. A varredura lexical e o boot localizado de 60 quadros passaram.

Isso fecha a tradução textual dos itens e ações catalogados. Na planilha da Leste, 97 registros continuam identificados como revisão apenas textual; eles não foram reclassificados como validação visual. A cobertura visual completa da segunda ilha continua pendente para esses registros.

### Revisão linguística dos 97 registros da Leste

Os 97 IDs únicos foram conferidos contra o original e as regras PT-BR atuais. A varredura dos termos PT-PT selecionados não encontrou ocorrências. Oito IDs foram refinados: seis usos de “laranja sanguínea”/“laranjeira sanguínea” passaram a grafia sem hífen; “NEW PLAN: Hieroglyphic Stele” virou “NOVO PLANO: estela hieroglífica”; e o rótulo “Hieróglifo” perdeu um espaço final. Os outros 89 textos foram mantidos. A planilha e `idiomas/pt-BR.json` foram atualizados juntos.

A revisão textual está fechada para esses 97 registros. A coluna de verificação continua apontando que a evidência visual individual em jogo está pendente; não foi feita afirmação de validação em 1×, 2× ou 3× para os itens sem captura.

### Primeira rodada textual da terceira ilha

A planilha [VALIDACAO-TERCEIRA-ILHA.csv](VALIDACAO-TERCEIRA-ILHA.csv) reúne 114 registros relacionados à terceira ilha: 26 posições de nomes de áreas, 36 do diário e objetivos do Lorde Stickywyck e 52 registros de itens, descrições e notificações compartilhadas. Todos foram comparados com o original e com a tabela efetiva. Itens marcados TEMP, inclusive entradas sem adaptação, continuam identificados como presença em jogo pendente.

Foram padronizados “Planícies dos Gêiseres”, “Mirante do Vulcão”, “Teatro Antigo” e “Poça de Maré”. “Gêiser” segue a grafia usada pelo [Serviço Geológico do Brasil](https://sgb.gov.br/vulcoes); “poça de maré” aparece no [Guia do Naturalista do Projeto Coral Vivo](https://coralvivo.org.br/wp-content/uploads/2022/08/Guia_do_Naturalista_Digital_0822.pdf#page=20). Os objetivos “Chegar à última ilha” foram alinhados à terceira ilha, e o nome “Cume do Vulcão” agora coincide com o mapa e o aviso de conclusão.

O diário recebeu ajustes de fluidez e concordância, incluindo a frase sobre Elizabeth, o coco que acompanha Stickywyck, e a referência à coleta de lixo. Também foram revisados nomes ligados ao templo, à coroa, às fontes termais e aos gêiseres. As entradas TEMP não foram tratadas como conteúdo confirmado do jogador.

A validação visual desta ilha permanece pendente: o boot localizado curto passou em 60/60 quadros e a captura mostra apenas a tela inicial. Nenhum painel da terceira ilha foi marcado como visto, e ainda não há comparação de cantos, cortes ou bordas em 1×, 2× e 3×. Acompanhe esse estágio em [VALIDACAO-TEXTURAS.md](VALIDACAO-TEXTURAS.md).

### Segunda rodada textual bruta da terceira ilha

A varredura das tabelas originais por referências ao vulcão, ao povo da Lhama, aos hieróglifos, ao mapa do tesouro e à canoa acrescentou 37 IDs à planilha, levando o total a 151 registros. Entraram nomes e descrições dos hieróglifos e do mapa, notificações de coleta, o diário de Lorde Reginald Stickywyck, textos do vulcão, plataformas e canoa.

Foi traduzida a descrição da espada de Barba Barba que ainda estava em inglês. Também foram alinhados os nomes das praias e da selva ao norte e ao sul do vulcão, a coroa do Rei Lhama, o manuscrito e os avisos de tesouro; algumas descrições receberam ajustes de fluidez e de vocabulário PT-BR. Os registros TEMP continuam identificados como presença em jogo pendente, e nenhum texto foi marcado como visualmente confirmado.

A tentativa de acesso com os saves e estados locais não chegou à terceira ilha. A tradução permanece local; a validação em jogo, as capturas e a comparação de bordas em 1×, 2× e 3× continuam para uma rodada posterior.

### Auditoria de cobertura da terceira ilha

O cruzamento das tabelas originais com os termos dos locais, objetivos, diário, lhamas, hieróglifos, tesouro e canoa encontrou diálogos compartilhados sobre lhamas e piratas, traduzidos nos IDs `0:8728` e `0:8723`. Com a varredura final das descrições e notificações, a planilha totaliza 156 IDs. As três variantes repetidas de Praia Sul do Vulcão, Praia Norte do Vulcão e Selva Norte do Vulcão foram alinhadas.

O cruzamento entre a planilha e a tabela ativa do idioma encontrou 12 traduções que estavam documentadas, mas ainda sem vínculo por ID no JSON. Esses rótulos de área, o trono do Rei Lhama e o aviso de descoberta da ilha foram adicionados. A varredura final acrescentou duas descrições do mapa do tesouro (`0:1821` e `0:3076`) e o aviso de desbloqueio do diário de Barba Barba (`0:7473`), já traduzidos no JSON, além da mensagem compartilhada sobre o Capitão Bigodes (`0:8723`), adaptada do português de Portugal. Agora os 156 registros têm tradução PT-BR associada ao ID e nenhum repete o original em inglês. Dezoito registros cuja coluna portuguesa da ISO está marcada como TEMP também receberam tradução; resta confirmar se aparecem no jogo. A busca ainda encontrou comandos de depuração e passagens dos diários das ilhas anteriores, que não pertencem ao conteúdo jogável exclusivo da terceira ilha. A cobertura visual permanece pendente.

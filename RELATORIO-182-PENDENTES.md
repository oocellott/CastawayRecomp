# Relatório das 182 posições preservadas — Castaway Recomp 0.1.6

## Resumo

O registro atual contém 182 IDs preservados. A revisão dos textos originais da ISO mostra que quase todos são nomes próprios, raças com nomes internacionais, identificadores ou modelos de formatação. Portanto, “182 pendentes” não significa 182 frases em inglês sem tradução.

| Grupo | Quantidade | Recomendação |
|---|---:|---|
| Nomes de raças e nomes próprios | 131 | Manter por padrão; só revisar nomes com sentido/pun em contexto jogável. |
| Texto igual ao português ou nome próprio | 19 | Em geral manter; `Social`, `Sim 1–8` e os nomes de raças já funcionam em PT-BR. |
| Identificadores | 17 | Não traduzir; são referências internas. |
| Nomes ou controles | 7 | Manter nomes, símbolos e formatos; não há prosa para traduzir. |
| Formatos numéricos | 4 | Preservar placeholders; avaliar símbolo monetário apenas se usado em Castaway. |
| Rótulos de controle | 4 | Preservar tokens; eles são substituídos pelo programa. |

### O que há entre os nomes

Os 131 IDs de “Nomes de raças e nomes próprios” se dividem em 31 nomes de raças e 100 nomes do catálogo. Outros dois nomes de raças aparecem na categoria “Texto igual”: `Oriental` e `Cocker Spaniel`. A lista também contém nomes próprios fora desses 131, como `I.E. Bradley`, `Whiskerton` e `Ginger`. Todos aparecem individualmente na tabela abaixo com seus IDs.

**Conclusão prática:** não recomendo uma tradução automática em lote dos 182. A prioridade de revisão manual é baixa. Os únicos candidatos condicionais são os formatos de moeda/horário e os termos “Razzle” e “Floaters”, caso apareçam ao jogador como nomes comuns. A presença desses recursos na campanha Castaway ainda não está confirmada; vários pertencem a tabelas compartilhadas.

## Como ler o inventário

A coluna “Texto original” reproduz a string inglesa da ISO. “Categoria” vem de `idiomas/revisao-final.json`. A recomendação leva em conta o tipo de dado, não confirma que o texto apareça no jogo.

## Inventário completo

| ID | Categoria | Texto original | Avaliação |
|---|---|---|---|
| `0:2994` | Identificador | `TEMP accessory_message.catalog.0.name` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:2995` | Identificador | `TEMP accessory_message.catalog.0.description` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:2996` | Identificador | `TEMP accessory_message.catalog.0.shortName` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:3384` | Identificador | `TEMP hut_placement_00.catalog.0.name` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:3385` | Identificador | `TEMP hut_placement_00.catalog.0.description` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:3386` | Identificador | `TEMP hut_placement_00.catalog.0.shortName` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:3556` | Identificador | `ResFile.exe autostring` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:4172` | Identificador | `TEMP scenery_parkingmeter` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:4173` | Identificador | `TEMP scenery_parkingmeter` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:5289` | Identificador | `TEMP zz_move_a__tron` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:5290` | Identificador | `TEMP zz_move_a__tron` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:7411` | Identificador | `$Object` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:8327` | Identificador | `$Me` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:8422` | Identificador | `$Me` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:8737` | Identificador | `$Me` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:11935` | Identificador | `TEMP TaskComplete` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `0:11936` | Identificador | `TEMP TaskComplete` | Não traduzir: o texto funciona como chave, referência de recurso ou variável interna. |
| `2:8` | Igual/nome próprio | `I.E. Bradley` | Manter: nome já está correto como nome. |
| `2:24` | Igual/nome próprio | `Slim Freddie` | Manter: nome já está correto como nome. |
| `2:28` | Igual/nome próprio | `Kiki Blunt` | Manter: nome já está correto como nome. |
| `2:29` | Igual/nome próprio | `Urangoo McBain` | Manter: nome já está correto como nome. |
| `3:766` | Igual/nome próprio | `Sim 1` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:767` | Igual/nome próprio | `Sim 2` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:768` | Igual/nome próprio | `Sim 3` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:769` | Igual/nome próprio | `Sim 4` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:770` | Igual/nome próprio | `Sim 5` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:771` | Igual/nome próprio | `Sim 6` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:772` | Igual/nome próprio | `Sim 7` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:773` | Igual/nome próprio | `Sim 8` | Manter: “Sim” já é a forma PT-BR adotada. |
| `3:1144` | Nome/controle | `Whiskerton` | Manter: nome de personagem/animal. |
| `3:1145` | Nome/controle | `Ginger` | Manter: nome de personagem/animal. |
| `3:1146` | Nome/controle | `Maxwell` | Manter: nome de personagem/animal. |
| `3:1459` | Rótulo/controle | `<money>` | Não traduzir o conteúdo entre < >; o runtime usa esses tokens para substituir valores. |
| `3:1460` | Rótulo/controle | `<money2>` | Não traduzir o conteúdo entre < >; o runtime usa esses tokens para substituir valores. |
| `3:1461` | Formato numérico | `$<1000s>,<100s>` | Preservar os placeholders. Só considerar adaptar símbolos e separadores após confirmar que Castaway exibe esse formato. |
| `3:1462` | Formato numérico | `¢<1000s>,<100s>` | Preservar os placeholders. Só considerar adaptar símbolos e separadores após confirmar que Castaway exibe esse formato. |
| `3:1463` | Rótulo/controle | `<1000s>,<100s>` | Não traduzir o conteúdo entre < >; o runtime usa esses tokens para substituir valores. |
| `3:1464` | Formato numérico | `$<100s>` | Preservar os placeholders. Só considerar adaptar símbolos e separadores após confirmar que Castaway exibe esse formato. |
| `3:1465` | Formato numérico | `¢<100s>` | Preservar os placeholders. Só considerar adaptar símbolos e separadores após confirmar que Castaway exibe esse formato. |
| `3:1466` | Rótulo/controle | `<100s>` | Não traduzir o conteúdo entre < >; o runtime usa esses tokens para substituir valores. |
| `3:1526` | Nome próprio/raça | `Airedale Terrier` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1527` | Nome próprio/raça | `Akita` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1531` | Nome próprio/raça | `Golden Retriever` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1539` | Nome próprio/raça | `Labradoodle` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1540` | Nome próprio/raça | `Labrador Retriever ↵` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1542` | Nome próprio/raça | `Pointer` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1543` | Nome próprio/raça | `Poodle` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1544` | Nome próprio/raça | `Rottweiler` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1547` | Nome próprio/raça | `Vizsla` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1548` | Nome próprio/raça | `Weimaraner` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1549` | Nome próprio/raça | `Boxer` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1550` | Nome próprio/raça | `Chow Chow` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1551` | Nome próprio/raça | `Collie` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1553` | Nome próprio/raça | `Doberman Pinscher` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1558` | Nome próprio/raça | `Manx` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1560` | Nome próprio/raça | `Ocicat` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1562` | Igual/nome próprio | `Oriental` | Manter a nomenclatura internacional da raça. |
| `3:1564` | Nome próprio/raça | `Ragdoll` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1570` | Nome próprio/raça | `Bombay` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1573` | Nome próprio/raça | `Chartreux` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1576` | Nome próprio/raça | `Maine Coon` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1578` | Nome próprio/raça | `Basenji` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1580` | Nome próprio/raça | `Harrier` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1582` | Nome próprio/raça | `Jack Russell Terrier` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1587` | Nome próprio/raça | `Pug` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1588` | Nome próprio/raça | `Puggle` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1589` | Nome próprio/raça | `Beagle` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1590` | Nome próprio/raça | `Schipperke` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1591` | Nome próprio/raça | `Shiba Inu` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1592` | Nome próprio/raça | `Shnoodle` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1599` | Nome próprio/raça | `Bull Terrier` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1600` | Nome próprio/raça | `Chihuahua` | Manter o nome oficial internacional; adaptação é opcional e pode divergir da nomenclatura usada no Brasil. |
| `3:1601` | Igual/nome próprio | `Cocker Spaniel` | Manter a nomenclatura internacional da raça. |
| `3:1604` | Nome/controle | `άβγδεέζηήθιίϊΐκλμνξοόπρστυύϋφχψωώ* ↵ ΆΓΔΈΉΘΊΪΛΞΠΣΎΦΧΨΩΏ«»ςας* ↵ ΑΆΒΓΔΕΈΖΗΉΘΙΊΪΚΛΜΝΞΟΠΡΣΤΥΎΦΧΨΩΏ* ↵ Αάβγδεέζηήθιίϊΐκλμνξοόπρστυύϋφχψωώ* ↵ àéèìóòùÀÉÈÌÓÒÙ* ↵ æøåÆØÅ* ↵ ąćęłńóśźżĄĆĘŁŃÓŚŹŻ„”* ↵ áàãâçéêíóôõúÁÀÂÃÇÉÊÍÓÔÕÚ* ↵ áéíñóúüÁÉÍÑÓÚÜ¿¡* ↵ åäöÅÄÖ* ↵ ªº* ↵ OΌ* ↵ end*` | Manter: sequência de glifos para teste de caracteres, não é texto de interface. |
| `3:1681` | Nome/controle | `<hour>:<minutes> <meridian>` | Manter os tokens do relógio; uma eventual conversão para 24 horas exige confirmar o formato no runtime. |
| `3:1682` | Nome/controle | `<hour><:><min><am-pm>` | Manter os tokens do relógio; uma eventual conversão para 24 horas exige confirmar o formato no runtime. |
| `3:1683` | Nome/controle | `:` | Manter os tokens do relógio; uma eventual conversão para 24 horas exige confirmar o formato no runtime. |
| `3:1802` | Igual/nome próprio | `T` | Manter: não é prosa e pode ser usada como símbolo. |
| `3:1806` | Igual/nome próprio | `S` | Manter: não é prosa e pode ser usada como símbolo. |
| `3:2326` | Nome próprio/raça | `Babette` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2327` | Nome próprio/raça | `Lambert` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2329` | Nome próprio/raça | `Bella` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2330` | Nome próprio/raça | `Simpson` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2332` | Nome próprio/raça | `Betty` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2333` | Nome próprio/raça | `Newbie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2335` | Nome próprio/raça | `Bob` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2336` | Nome próprio/raça | `Newbie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2338` | Nome próprio/raça | `Boogie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2339` | Nome próprio/raça | `Howard` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2341` | Nome próprio/raça | `Buck` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2342` | Nome próprio/raça | `Oakely` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2344` | Nome próprio/raça | `Buddy` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2345` | Nome próprio/raça | `Newbie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2347` | Nome próprio/raça | `Buster` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2348` | Nome próprio/raça | `Hardiman` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2350` | Nome próprio/raça | `Charlie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2351` | Nome próprio/raça | `Prescott` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2353` | Nome próprio/raça | `Cindy Lou` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2354` | Nome próprio/raça | `Boyle` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2356` | Nome próprio/raça | `Claire` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2357` | Nome próprio/raça | `Seville` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2359` | Nome próprio/raça | `Daisy` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2360` | Nome próprio/raça | `Simpson` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2362` | Nome próprio/raça | `Dan` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2363` | Nome próprio/raça | `Hardiman` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2365` | Nome próprio/raça | `Deltoid` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2366` | Nome próprio/raça | `Lambert` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2368` | Nome próprio/raça | `Dottie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2369` | Nome próprio/raça | `Simpson` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2371` | Nome próprio/raça | `Eddie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2372` | Nome próprio/raça | `Howard` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2374` | Nome próprio/raça | `Falafel` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2375` | Nome próprio/raça | `May` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2377` | Nome próprio/raça | `Fauntleroy` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2378` | Nome próprio/raça | `Townsend` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2380` | Nome próprio/raça | `Mobius` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2381` | Nome próprio/raça | `Howard` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2383` | Nome próprio/raça | `Hamhock` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2384` | Nome próprio/raça | `Oakely` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2386` | Nome próprio/raça | `Henrietta` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2387` | Nome próprio/raça | `Townsend` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2389` | Nome próprio/raça | `Hilary` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2390` | Nome próprio/raça | `Duff` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2392` | Nome próprio/raça | `Honey Butter` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2393` | Nome próprio/raça | `Pickens` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2395` | Nome próprio/raça | `Huckleberry` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2396` | Nome próprio/raça | `Wong` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2398` | Nome próprio/raça | `Jim` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2399` | Nome próprio/raça | `Lester` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2401` | Nome próprio/raça | `Joyce` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2402` | Nome próprio/raça | `Howard` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2404` | Nome próprio/raça | `Kate` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2405` | Nome próprio/raça | `Hardiman` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2407` | Nome próprio/raça | `Kiki` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2408` | Nome próprio/raça | `Pickens` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2410` | Nome próprio/raça | `Linda` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2411` | Nome próprio/raça | `Townsend` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2413` | Nome próprio/raça | `Lola` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2414` | Nome próprio/raça | `Duff` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2416` | Nome próprio/raça | `Lucky` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2417` | Nome próprio/raça | `Oakely` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2419` | Nome próprio/raça | `Marsha` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2420` | Nome próprio/raça | `Worthington` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2422` | Nome próprio/raça | `Mira` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2423` | Nome próprio/raça | `May` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2425` | Nome próprio/raça | `Morty` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2426` | Nome próprio/raça | `Howard` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2428` | Nome próprio/raça | `Oscar` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2429` | Nome próprio/raça | `Simpson` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2431` | Nome próprio/raça | `Paisley` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2432` | Nome próprio/raça | `Prescott` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2434` | Nome próprio/raça | `Patty` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2435` | Nome próprio/raça | `Prescott` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2437` | Nome próprio/raça | `Penelope` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2438` | Nome próprio/raça | `Arnold` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2440` | Nome próprio/raça | `Presto` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2441` | Nome próprio/raça | `Parker` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2443` | Nome próprio/raça | `Rufus` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2444` | Nome próprio/raça | `Oakely` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2446` | Nome próprio/raça | `Shnookems` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2447` | Nome próprio/raça | `Simpson` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2449` | Nome próprio/raça | `Smokey` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2450` | Nome próprio/raça | `Simpson` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2452` | Nome próprio/raça | `Timothy P.` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2453` | Nome próprio/raça | `Pickens` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2455` | Nome próprio/raça | `Varian` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2456` | Nome próprio/raça | `Parker` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2458` | Nome próprio/raça | `Walter` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2459` | Nome próprio/raça | `Mellon` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2461` | Nome próprio/raça | `Wanda` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2462` | Nome próprio/raça | `Mellon` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2464` | Nome próprio/raça | `Whiskers` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2465` | Nome próprio/raça | `Newbie` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2467` | Nome próprio/raça | `Whistle` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2468` | Nome próprio/raça | `Pickens` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2470` | Nome próprio/raça | `William` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2471` | Nome próprio/raça | `Townsend` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2473` | Nome próprio/raça | `Yappy` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2474` | Nome próprio/raça | `Lester` | Manter: nome de personagem/animal. Só traduzir apelidos com sentido se forem confirmados em contexto. |
| `3:2561` | Igual/nome próprio | `Social` | Manter: “Social” já é português e corresponde ao rótulo original. |
| `3:2567` | Igual/nome próprio | `Razzle` | Só traduzir se aparecer como texto comum em Castaway; no grupo, está junto a nomes de locais/ambientes de recursos compartilhados. |
| `3:2614` | Igual/nome próprio | `Floaters` | Só traduzir se aparecer como texto comum em Castaway; no grupo, está junto a nomes de locais/ambientes de recursos compartilhados. |

## Revisão recomendada

- **Preservar:** nomes próprios, sobrenomes, nomes de pets e nomes oficiais de raças. Alguns podem ter apelidos traduzíveis, mas a planilha não contém contexto para decidir sem risco de alterar nomes do jogo.
- **Preservar os códigos:** IDs, variáveis, `<money>`, `<hour>`, `<minutes>` e outros marcadores são interfaces entre dados e runtime; traduzir o token pode quebrar a substituição.
- **Verificar antes de mexer:** os quatro modelos monetários com `$`/`¢` e as máscaras de horário. Se forem visíveis em Castaway, vale uma localização específica para moeda/formato brasileiro, mantendo intactos os placeholders e validando em execução.
- **Baixa prioridade:** `Razzle` e `Floaters` estão no trecho de nomes de locais de recursos compartilhados. Se forem exibidos como nome próprio, manter; se forem texto descritivo, revisar a redação em contexto.
- **Limite da conclusão:** esta análise classifica as strings da ISO e recomenda o que fazer; não prova que os 182 IDs sejam usados pela campanha nem substitui teste visual.

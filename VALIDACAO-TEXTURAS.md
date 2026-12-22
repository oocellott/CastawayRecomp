# Correção visual de interfaces

As linhas em ângulo reto foram reproduzidas em bordas de painéis de interface ao renderizar acima da escala nativa. O ajuste do shader usa a cobertura de pixels nativa em peças planas indexadas próximas à interface e recupera a interpolação no interior das peças.

## Verificação

- Comparação visual do mesmo menu antes e depois em 2×, com desaparecimento da linha observada no recorte testado.
- Verificação visual em 1×, 2× e 3×, incluindo formatos 4:3 e 16:9 nos casos testados.
- Cenas curtas de praia e ocupação verificadas em 2× e 3×.
- Teste de idempotência do ajuste e preparação completa em instalação isolada concluídos.

## Diálogo de salvamento

Nesta rodada, o teste abriu Salvar/Sair, escolheu Salvar e o cartão 1 em um cartão descartável. O diálogo “Salvar o jogo no cartão de memória 1?” foi inspecionado em 1×, 2× e 3× com tela larga. Nos recortes examinados, as linhas em ângulo reto das imagens originais não ficaram visíveis.

O teste usou um estado local já carregado e o runtime com a correção integrada. As novas redações do tutorial foram verificadas automaticamente. Outros painéis, equipamentos e configurações ainda exigem conferência visual durante a campanha.

O instalador mantém a versão 0.1.3. Para aplicar a correção em uma instalação existente, feche o jogo e o launcher e execute o instalador atualizado para reparar a instalação. O launcher solicita nova preparação quando detecta ajustes anteriores. A ISO e os saves são preservados. A busca de atualizações não detecta alterações dentro da mesma versão.

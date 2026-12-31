# Oito grafos conceituais operáveis
Cada g01.json a g08.json mantém nós, relações internas tipadas, fonte e nota de escopo. O catálogo de nós é único, com IDs locais estáveis e QIDs apenas quando consultados. Arestas são relações analíticas internas, não declarações do Wikidata. Não fazer sameAs da empresa.

- nos.csv: 172 linhas de conceitos (167 históricas + cinco complementos).
- arestas.csv: 51 relações internas, por grafo, com fonte e escopo.
- pertencimento.csv: associação conceitual por grafo, inclusive nós de ligação entre eixos.
- fontes.csv: catálogo das referências.

Não confundir documentação de uma relação com garantia de ranking ou validade universal. Candidatos sem QID permanecem pendentes. Validar via python3 tools/validate_graphs.py no repositório.

## Camada de navegação editorial (28/12/2026)
[paginas-pilar.csv](paginas-pilar.csv) mapeia os 16 eixos às URLs canônicas e a três grafos candidatos; [ligacoes-editoriais.csv](ligacoes-editoriais.csv) registra 48 links direcionados observados no HTML. Relações são de navegação, não P279, P31, sameAs ou declarações Wikidata; preservar oito grafos conceituais e não criar QID empresarial.

## Organização por três níveis (31/12/2026)
[camadas-conceituais.csv](camadas-conceituais.csv) classifica cada nó em um eixo e nível; 81 referências QID distintas, com status. Os 167 IDs históricos e suas 40 relações foram preservados. Cinco complementos e 11 relações explicativas locais foram anexados. Para o significado e limites, consultar a [arquitetura semântica](https://github.com/dapuraaeo/semantica/blob/main/wikidata/arquitetura-3-niveis.md).

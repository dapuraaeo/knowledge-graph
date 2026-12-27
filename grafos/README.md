# Oito grafos conceituais operáveis
Cada g01.json a g08.json mantém nós, relações internas tipadas, fonte e nota de escopo. O catálogo de nós é único, com IDs locais estáveis e QIDs apenas quando consultados. Arestas são relações analíticas internas, não declarações do Wikidata. Não fazer sameAs da empresa.

- nos.csv: 167 candidatos de conceitos.
- arestas.csv: 40 relações internas, por grafo, com fonte e escopo.
- pertencimento.csv: associação conceitual por grafo, inclusive nós de ligação entre eixos.
- fontes.csv: catálogo das referências.

Não confundir documentação de uma relação com garantia de ranking ou validade universal. Candidatos sem QID permanecem pendentes. Validar via python3 tools/validate_graphs.py no repositório.

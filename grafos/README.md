# Oito grafos conceituais operáveis
Cada g01.json a g08.json mantém nós, relações internas tipadas, fonte e nota de escopo. O catálogo de nós é único, com IDs locais estáveis e QIDs apenas quando consultados. Arestas são relações analíticas internas, não declarações do Wikidata. Não fazer sameAs da empresa.

- nos.csv: 167 candidatos de conceitos.
- arestas.csv: 40 relações internas, por grafo, com fonte e escopo.
- pertencimento.csv: associação conceitual por grafo, inclusive nós de ligação entre eixos.
- fontes.csv: catálogo das referências.

Não confundir documentação de uma relação com garantia de ranking ou validade universal. Candidatos sem QID permanecem pendentes. Validar via python3 tools/validate_graphs.py no repositório.

## Camada de navegação editorial (28/12/2026)
[paginas-pilar.csv](paginas-pilar.csv) mapeia os 16 eixos às URLs canônicas e a três grafos candidatos; [ligacoes-editoriais.csv](ligacoes-editoriais.csv) registra 48 links direcionados observados no HTML. Relações são de navegação, não P279, P31, sameAs ou declarações Wikidata; preservar oito grafos conceituais e não criar QID empresarial.

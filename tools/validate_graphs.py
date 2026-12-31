from pathlib import Path
import csv, json, re
ROOT=Path(__file__).resolve().parents[1]/'grafos'
def rows(file): return list(csv.DictReader((ROOT/file).open(encoding='utf-8')))
nodes=rows('nos.csv');edges=rows('arestas.csv');sources={r['id']:r['url'] for r in rows('fontes.csv')}
index={n['id']:n for n in nodes}
assert len(index)==len(nodes)
assert all(not n['qid'] or re.fullmatch(r'Q[1-9][0-9]*',n['qid']) for n in nodes)
assert all(n['rotulo'].casefold() not in {'dapura','dapura aeo'} for n in nodes), 'Marca empresarial fora dos grafos de conceitos'
gidset=set()
for f in sorted(ROOT.glob('g[0-9][0-9].json')):
    g=json.loads(f.read_text(encoding='utf-8')); gid=g['grafo'];gidset.add(gid)
    ids={n['id'] for n in g['nos']}
    assert ids<=set(index) and len(ids)==len(g['nos'])
    assert all({**n,'qid':n['qid'] or ''}==index[n['id']] for n in g['nos']), 'Snapshot divergente do catálogo de nós'
    assert all(e['origem'] in ids and e['destino'] in ids and sources[e['fonte_id']]==e['fonte'] and e['status']=='relacao_interna_documentada' for e in g['arestas'])
    assert {(e['origem'],e['relacao_local'],e['destino']) for e in g['arestas']}=={(e['origem'],e['relacao_local'],e['destino']) for e in edges if e['grafo']==gid}
assert gidset=={f'G{i}' for i in range(1,9)}
assert all(e['origem'] in index and e['destino'] in index and sources[e['fonte_id']]==e['fonte'] for e in edges)
assert {(r['grafo'],r['id_conceito']) for r in rows('pertencimento.csv')}=={(json.loads(f.read_text())['grafo'],n['id']) for f in ROOT.glob('g[0-9][0-9].json') for n in json.loads(f.read_text())['nos']}
print(f'OK: {len(gidset)} grafos, {len(nodes)} nos, {len(edges)} relações com fonte. Não valida afirmações externas no Wikidata.')

# Validação independente da camada editorial: sem converter links em afirmações externas.
pages=rows('paginas-pilar.csv')
links=rows('ligacoes-editoriais.csv')
page_by_id={p['eixo']:p for p in pages}
assert set(page_by_id)=={f'E{i:02}' for i in range(1,17)} and len(pages)==16
assert len({p['url'] for p in pages})==16
assert all(p['url'].startswith('https://dapura.ia.br/blog/') and len({p['grafo_1'],p['grafo_2'],p['grafo_3']})==3 and {p['grafo_1'],p['grafo_2'],p['grafo_3']}<=gidset and p['faq_local']=='3' for p in pages)
assert len(links)==48 and len({(l['origem'],l['destino']) for l in links})==48
for l in links:
    assert l['origem']!=l['destino'] and l['url_origem']==page_by_id[l['origem']]['url'] and l['url_destino']==page_by_id[l['destino']]['url']
    assert l['relacao']=='liga_editorialmente_a'
assert all(sum(l['origem']==p for l in links)==3 for p in page_by_id)
print('OK: 16 páginas-pilar e 48 ligações editoriais, camada separada.')

# Coerência das três camadas e dos identificadores consultados.
layers=rows('camadas-conceituais.csv')
manifest=json.loads((ROOT/'versao-catalogo.json').read_text(encoding='utf-8'))
assert len(layers)==len(nodes)==manifest['linhas']
assert len({n['qid'] for n in nodes if n['qid']})==manifest['qids_distintos']
assert len([n for n in nodes if n['qid']])==manifest['qids_distintos']
assert len({l['id_conceito'] for l in layers})==len(nodes)
assert {l['id_conceito'] for l in layers}==set(index)
assert all(l['conceito']==index[l['id_conceito']]['rotulo'] and l['eixo']==index[l['id_conceito']]['eixo'] and l['qid_referencia']==index[l['id_conceito']]['qid'] and l['status']==index[l['id_conceito']]['status'] for l in layers)
def level(e):
    return 'N1' if e in {'E02','E03','E13','E14','E15','E16'} else 'N2' if e in {'E04','E05','E06','E07','E08','E09'} else 'N3'
assert all(l['nivel'].startswith(level(l['eixo'])) for l in layers)
assert len(edges)==len({(e['grafo'],e['origem'],e['relacao_local'],e['destino']) for e in edges})==manifest['relacoes_locais']
print('OK: %s linhas, %s QIDs distintos, três níveis, %s relações internas; nenhuma inferência de identidade empresarial.' % (manifest['linhas'],manifest['qids_distintos'],manifest['relacoes_locais']))

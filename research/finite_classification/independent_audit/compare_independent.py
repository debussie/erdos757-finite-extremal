"""Compare our independently derived rows and explicit bottoms with Claude.

Usage: python3 compare_independent.py PATH_TO_CLAUDE_ROUND3
The mathematical derivation and our generators do not import Claude code.
Only this explicit after-the-fact comparison imports it.
"""
import sys,json
from pathlib import Path
from independent_counting import independently_possible
from independent_bottoms import graph,same
source=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(source/'src'))
from peeltypes import types
from peel_drive import subcubic_graphs

for n,t in ((16,7),(18,8),(20,9),(22,10)):
    comparisons=0
    for m in range(n-1):
        ours=independently_possible(n,m,t)
        theirs=types(n,m,t)
        O={(tuple(r['degrees']),r['bottom_edges'],r['max_matching'],r['min_L_edges'],r['max_L_edges']) for r in ours}
        T={(tuple(r['degs']),r['mb'],r['nu_max'],r['E_min'],r['E_max']) for r in theirs}
        assert O==T,(n,m,O^T)
        comparisons+=1
    print('PASS all type rows n',n,'tau',t,'edge counts checked',comparisons,flush=True)

data=json.loads(Path(__file__).with_name('independent_bottoms.json').read_text())
for row in data:
    M,k,E=row['M'],row['matching_bound'],row['edge_count']
    ours=[graph(M,es) for es in row['graphs']]
    theirs=[graph(M,es) for es in subcubic_graphs(M,k,E)]
    assert len(ours)==len(theirs),(M,k,E,len(ours),len(theirs))
    for g in ours:
        assert sum(same(g,h) for h in theirs)==1,(M,k,E)
    print('PASS bottom list M',M,'matching<=',k,'edges',E,'classes',len(ours),flush=True)
print('PASS: all 16 needed bottom lists agree up to explicit adjacency-preserving isomorphism')

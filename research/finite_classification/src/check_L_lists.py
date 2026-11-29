"""check_L_lists.py -- completeness of the lists of bottom graphs by orbit counting:
sum over the listed isomorphism classes of M!/|Aut| must equal the number of labelled admissible graphs
counted independently by count_L.cpp (plain depth-first search).
usage: python3 src/check_L_lists.py "M E nu" ["M E nu" ...]"""
import sys, os, math, subprocess
import networkx as nx
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from peel_drive import subcubic_graphs
HERE = os.path.dirname(os.path.abspath(__file__))
ok = True
for arg in sys.argv[1:]:
    M, E, nu = map(int, arg.split())
    Ls = subcubic_graphs(M, nu, E)
    tot = 0
    for es in Ls:
        G = nx.Graph(); G.add_nodes_from(range(M)); G.add_edges_from(es)
        tot += math.factorial(M) // sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(G, G).isomorphisms_iter())
    r = subprocess.run([os.path.join(HERE, "..", "bin_count_L"), str(M), str(E), str(nu)], capture_output=True, text=True)
    lab = int(r.stdout.split("labelled graphs")[1].split()[0])
    ok &= lab == tot
    print(f"M={M} E={E} nu<={nu}: {len(Ls)} classes, sum of M!/|Aut| = {tot}, labelled count = {lab}: {'equal' if lab == tot else 'DIFFERENT'}", flush=True)
print("ALL LISTS COMPLETE" if ok else "MISMATCH")

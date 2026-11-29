"""hyp_tools.py -- helpers shared by the round-3 scripts (canonical forms through bin_canon_tool, file I/O)."""
import subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

def canon_many(items):
    """items: list of (n, edges).  Returns list of (canonical edge tuple, sparse flag)."""
    inp = "".join(f"{n} " + " ".join(f"{a} {b} {c}" for a, b, c in E) + "\n" for n, E in items)
    r = subprocess.run([os.path.join(HERE, "..", "bin_canon_tool")], input=inp, capture_output=True, text=True, check=True)
    out = []
    for line in r.stdout.splitlines():
        body, s = line[1:].split("S=")
        v = list(map(int, body.split()))
        out.append((tuple(tuple(v[i:i + 3]) for i in range(0, len(v), 3)), s.strip() == "1"))
    return out

def read_H(fn):
    res = []
    for line in open(fn):
        if not line.startswith("H"):
            continue
        body = line[1:].split("#")[0]
        v = list(map(int, body.split()))
        res.append(tuple(tuple(v[i:i + 3]) for i in range(0, len(v), 3)))
    return res

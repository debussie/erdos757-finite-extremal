# Certificate and computational evidence index

All data needed for the portable checks are included in the source ZIP. Unlike the Zarankiewicz project, no separate large SAT-proof archive is required. Here, certificates are explicit mathematical realizations, exact rational obstruction data, and reproducible enumeration records; they are not DRAT/LRAT SAT certificates.

| Evidence | File or directory | Verification |
|---|---|---|
| Explicit 30-point set | [witness_n30_h17.txt](research/witnesses/witness_n30_h17.txt) | Exact seven-state transfer check and separate direct distance search |
| Other finite witnesses | [witnesses/](research/witnesses/) | Literal distance checks |
| Complete connected-class catalogue | [connected_le8.txt](research/catalogue/connected_le8.txt) | Independent exact canonical enumeration |
| Positive realizations | [census_certificates.txt](research/catalogue/census_certificates.txt) | 16,215 literal integer-set checks |
| Minimal negative classes | [minimal_candidates.txt](research/catalogue/minimal_candidates.txt) | Exhaustive containment comparison and exact midpoint feasibility |
| Exact obstruction and deletion evidence | [forbidden_exact.json](research/catalogue/forbidden_exact.json) | Rational linear systems and verified deletion witnesses |
| Finite exclusion outputs | [finite_classification/data/](research/finite_classification/data/) | Exhaustive reconstruction and sparsity rejection |
| Independent bottom-graph audit | [independent_audit/](research/finite_classification/independent_audit/) | Complete input enumeration and comparison |
| Original replay records | [logs/](research/logs/) | Historical computational evidence |
| Frozen research manifest | [SHA256SUMS.txt](research/SHA256SUMS.txt) | SHA-256 integrity of original files |

Run `sh tools/verify_snapshot.sh`, then the commands in [REPRODUCE.md](REPRODUCE.md). See [review/REVIEW.md](review/REVIEW.md) for verification limits. No incomplete larger search is offered as an exclusion certificate.

# Cross-model review and limitations

The human-directed project used ChatGPT (OpenAI) and Claude (Anthropic). This is AI-assisted mathematical research, not human peer review or endorsement by either provider.

## Original work and cross-checks

- Claude supplied the explicit 30-point set, the finite hypergraph peeling and reconstruction method, the initial small forbidden-configuration catalogue, and the original computation and verification records.
- ChatGPT independently verified the witness using exact transversal and direct distance methods and subsequently checked the transfer-table argument. The direct search recorded 24,638 Sidon subsets of size 17 and none of size 18.
- ChatGPT derived the bounded integer representation for saturated sets and additional structural reductions, reviewed by Claude.
- For the finite exclusions, the independent audit regenerated the input catalogues and arithmetic case tables, replayed the reconstruction, and checked the explicit witnesses and sparsity obstructions.
- For the forbidden catalogue, the independent generator matched all 16,617 connected classes; 16,215 positive certificates were checked directly, and exact rational enumeration verified all 17 minimal obstructions and every one-edge deletion.

## Evidence

- [Original Claude Round 3 report](../research/provenance/Claude_Round3_REPORT.md)
- [Original received archive](../research/provenance/Claude_Round3_received.zip)
- [Finite-classification independent audit](../research/finite_classification/independent_audit/AUDIT.md)
- [Fresh publication checks](../research/logs/portable_core_checks.log) and [finite replay](../research/logs/portable_finite_replay.log)
- [Proof note](../Proof.pdf)

## Boundaries

The original collaborator package is preserved as historical evidence; not every exploratory statement in it was included in the theorem claims or independently verified. The paper relies on the published Henning–Yeo inequality for the lower bound at 30 points. The broader constant is not improved, the larger 29- and 31-point searches are unfinished, and priority and human expert review remain unresolved. Refer to the top-level README and Proof.pdf for the precise scope of the publication.

# Publication and database contribution instructions

**Status:** reviewed computational evidence, unrefereed, prepared for human review. Nothing has been submitted or published by ChatGPT. Do not represent these checks as personal human review until you have actually completed your review.

## 1. Review the frozen release

- Read `note.pdf` and `RIGHTS.md`. Confirm creator attribution, mathematical statements, external references and redistribution rights. Check all links and review the archived materials for information you do not wish to publish.
- On macOS, a C++17 compiler and Python 3.10+ are needed. In Terminal, `xcode-select --install` installs the command-line tools if needed. Check `python3 --version` and `c++ --version`. From the extracted release folder run:

  ```sh
  shasum -a 256 -c SHA256SUMS.txt
  python3 verification/verify30.py
  CXX=c++ sh verification/run_core_checks.sh
  CXX=c++ sh verification/run_finite_replay.sh
  ```

  Save the terminal output. The first command checks file integrity; the second is the short witness check; the last two regenerate computational evidence. Running checks is not a substitute for reviewing mathematical reductions and references. Seek a human specialist's review if you cannot verify them yourself. Do not claim to have independently reviewed a source you have not inspected.

## 2. Zenodo

Create a separate report deposit (not a new version of the Zarankiewicz deposit). Upload the complete ZIP and the standalone PDF; select the PDF as default preview. Use your real name as creator if appropriate; confirm the authorship statement. Set version 1.0.0; use the actual publication date; resource type Publication / Report; language English. Review licenses in RIGHTS.md. Reserve or obtain the DOI when ready. No claim of human peer review or priority. Use the following metadata.

**Title:** Finite Extremal Values and Forbidden Configurations for Erdős Problem 757

**Description:** We investigate finite (4,5)-sets and their largest Sidon subsets. An explicit 30-point integer construction and the published Henning–Yeo transversal bound establish f(30)=17. We reproduce the finite determinations f(16)=10, f(18)=11, f(20)=12 and f(22)=13, which exclude constructions with density strictly below 5/9 on fewer than 29 points. We also derive an integer diameter bound for saturated sets and give a computer-assisted characterization, by 17 minimal forbidden configurations, of linear 3-uniform hypergraphs with at most eight edges that occur as subhypergraphs of progression hypergraphs of (4,5)-sets. An independent enumeration recovers all 16,617 connected classes; 16,215 positive realizations and the 17 minimal obstructions were checked exactly. The deposit includes source, certificates, logs and a technical note. Research was human-directed using ChatGPT and Claude; it has not received human peer review. No priority claim or improvement of the reported global 5/9 upper bound is made.

**Keywords:** Erdős problem 757; additive combinatorics; Sidon sets; arithmetic progressions; linear hypergraphs; forbidden configurations; computer-assisted proofs.

## 3. GitHub

Extract the release ZIP, create a new Git repository at its root, and add the actual Zenodo DOI to README.md. Publish a repository such as `erdos757-finite-extremal` under your existing account. Add the GitHub URL as a related resource to the Zenodo record. A GitHub release tag `v1.0.0` is useful; note that editing the README after the frozen ZIP means its checksum changes, so identify the original manifest as belonging to the Zenodo snapshot (or generate a new manifest for the GitHub version). Keep the original archive immutable. Do not claim human review in the release notes.

## 4. Contribution to the optimization-constants repository

Consult https://github.com/teorth/optimizationproblems/blob/main/CONTRIBUTING.md (AI-assisted contributions permitted, but contributor must review and verify the references and information). Review the current `constants/5b.md` and check for newer claims before submission. Fork the repository, create a branch, and propose a small addition to the additional comments for entry C5b, not a claim of a new best bound. Include the DOI and public source link in the reference. Preserve existing information and attribution.

Suggested additional comment (adapt to the current page's syntax and citation keys):

> An explicit 30-point (4,5)-set with largest Sidon subset of size 17 gives f(30)=17 by the rounded Henning–Yeo bound [reference]. This is below 4/7 at a finite size, but is not an improvement on the reported 5/9 construction bound. The accompanying exact checker verifies the 27,405 quadruples and excludes all 18-point Sidon subsets. The same note independently reproduces the finite exclusions at n=16,18,20,22 reported by another computational project; no priority is claimed.

If maintaining the bound-history table is desired, mention the separate October reader result with its own source and follow the maintainers' chronological-history rules. Do not replace 5/9 by 17/30 as the strongest reported upper bound. Do not modify the global bound table just to add a finite exact value. Prefer a focused PR and let the maintainers decide whether the historical 17/30 entry belongs in the table.

Suggested pull request title: `Record finite f(30)=17 for C_5b (Erdős #757)`

Suggested PR description:

> This proposes adding the exact finite value f(30)=17 to the comments for C_5b. The lower bound follows from Ma–Tang's use of Henning–Yeo; the upper bound is an explicit 30-point integer witness with standalone exact checkers. The report also gives a small forbidden-configuration census and finite reproducibility results. The proposed addition is not a claim to improve the currently reported asymptotic upper bound of 5/9, nor a claim of priority.
>
> Report/data: [ZENODO DOI]
>
> Code: [GITHUB URL]
>
> AI disclosure: research, code, and manuscript were developed with ChatGPT and Claude under human direction; cross-model computational checks are documented. [Add a precise description of the references and results you personally reviewed, and only after actually doing so.] No human peer review is claimed.

If the human review condition has not been met, do not submit the PR yet; first seek qualified review. Alternatively, send the preprint and the short verifier privately for feedback.

## 5. Informal X post (after links are public)

> A follow-up from our multi-model maths experiments: we found a 30-point (4,5)-set with largest Sidon subset 17, and checked a catalogue of 17 minimal forbidden progression configurations. Erdős #757 is still open. Sharing the note and code for anyone interested: [DOI]

Do not call the original problem solved. A 30-point finite result does not improve the reported 5/9 global bound. No priority claim.

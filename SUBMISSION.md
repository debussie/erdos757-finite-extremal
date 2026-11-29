# Publication and submission instructions

Use the same personal accounts and format as the previous Zarankiewicz release. This is a new research artifact, not a new version of the earlier Zenodo deposit. Read the proof and RIGHTS.md, review the archived files for privacy and redistribution, and verify the claims before publication. No human peer review or mathematical priority is claimed.

## 1. Zenodo

Upload `erdos757-finite-extremal-v1.0.0.zip`, `Erdos757_Finite_Results.pdf`, and `Erdos757_SHA256SUMS.txt`. Keep the ZIP compressed. The checksum file covers the ZIP and standalone PDF. Select the standalone PDF as the preview. The complete computational evidence is already in the ZIP.

**Title:** Finite Extremal Values and Forbidden Configurations for Erdős Problem 757

**Resource type:** Publication / Report

**Creator:** Use the same real-name attribution as the earlier deposit, if appropriate. Do not invent a credential or institutional affiliation.

**Version:** 1.0.0

**Publication date:** Actual publication date.

**Language:** English

**Description:**

We present a computer-assisted study of finite (4,5)-sets and their largest Sidon subsets. An explicit 30-point integer construction, together with the published Henning–Yeo transversal bound, establishes f(30) = 17. We independently reproduce the finite values f(16) = 10, f(18) = 11, f(20) = 12 and f(22) = 13.

The study also gives an integer diameter bound for saturated sets and a computational classification of 17 minimal forbidden configurations for linear 3-uniform hypergraphs with at most eight edges occurring as subhypergraphs of arithmetic-progression hypergraphs of (4,5)-sets. The independent enumeration covers 16,617 connected classes, and 16,215 positive realizations and all 17 minimal obstructions were checked exactly.

This deposit contains the mathematical proof note, explicit constructions, source code, computational evidence, cross-model review and reproducibility instructions. The research was human-directed using OpenAI's ChatGPT and Anthropic's Claude. It has not undergone human peer review. No claim of priority or improvement to the separately reported global upper bound of 5/9 is made.

**Keywords:** Erdős problem 757; additive combinatorics; Sidon sets; arithmetic progressions; linear hypergraphs; forbidden configurations; computer-assisted proof; AI-assisted research.

**Licenses:** Review RIGHTS.md before selecting CC BY 4.0 for original research materials and MIT for original code. Preserve any applicable upstream rights and licenses. No blanket permission has been established by the packaging process.

**Visibility:** Public after review. Reserve a new DOI or allow Zenodo to generate one at publication. Do not reuse the Zarankiewicz DOI.

## 2. GitHub

Extract the new ZIP. Its top-level folder `erdos757-finite-extremal` is the repository root. Use GitHub Desktop → File → Add Local Repository and initialize it there. Do not replace the existing README, .gitignore or licensing information. Add the new Zenodo DOI in the top-level README.md's Archival record section. Do not edit `research/` or its checksum manifest.

Repository name: `erdos757-finite-extremal`

Description: `Computer-assisted finite results and forbidden progression configurations for Erdős problem 757.`

Website: New Zenodo DOI URL.

Topics: `ai-research`, `combinatorics`, `computer-assisted-proof`, `mathematics`, `erdos-problems`, `sidon-sets`, `hypergraphs`.

Commit message: `Initial research release v1.0.0`.

Publish publicly after the rights/privacy review. A `v1.0.0` GitHub release is optional. Add the actual GitHub URL to the existing new Zenodo record under related works; check both public links in an incognito browser. No new deposit is needed to link the repository. The external Zenodo checksum file describes the immutable deposited ZIP and PDF, not a later GitHub-generated source archive.

## 3. Optimization-constants repository

After qualified human review, consult https://github.com/teorth/optimizationproblems and its current contribution guidelines. Propose a small addition to the comments for C5b recording f(30)=17, with the new DOI and source link. Do not claim an improved global upper bound or mathematical priority. Disclose that the research, code and manuscript were developed with ChatGPT and Claude under human direction. Describe only the sources and checks the human submitter actually reviewed. The original frozen [submission notes](research/SUBMISSION.md) include a fuller suggested contribution. Recheck current literature and contribution requirements before submission.

## 4. X

Suggested single post:

> Continuing our experiments with multi-model collaboration in mathematical research. ChatGPT and Claude explored Erdős #757, obtaining f(30) = 17 and a catalogue of 17 minimal forbidden progression configurations. The larger problem remains open. Feedback welcome. [DOI]

If desired, append the new GitHub URL. Use actual working links. Keep the tone casual and avoid claims of priority, resolution of the larger problem or completed human peer review.

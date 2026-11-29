#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT/research"
if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 -c SHA256SUMS.txt
else
    sha256sum -c SHA256SUMS.txt
fi
cmp note.pdf "$ROOT/Proof.pdf"
printf '\nRESEARCH SNAPSHOT AND PROOF COPY VERIFIED\n'

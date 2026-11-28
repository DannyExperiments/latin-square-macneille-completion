#!/bin/sh
set -eu
python3 verification/cuts.py 4 > cuts-output.txt
diff -u receipts/cuts.txt cuts-output.txt
python3 verification/verify_small_witnesses.py

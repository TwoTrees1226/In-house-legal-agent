#!/usr/bin/env bash
# Run before every publish, and before every push.
#
# A local commit can be recalled. A push cannot, and git history keeps the
# content after a later commit deletes it. So this check matters more at push
# time than at commit time.
#
# Usage:  tools/leakcheck.sh [path]          reads tools/leakwords.txt
#
# The wordlist is deliberately NOT committed with real values. Put your own
# client, counterparty, matter, product, firm and personal names in
# tools/leakwords.txt (one regex per line, '#' comments ignored). That file is
# gitignored.

set -u
ROOT="${1:-.}"
WORDS="$(dirname "$0")/leakwords.txt"

if [ ! -f "$WORDS" ]; then
  echo "no wordlist at $WORDS — copy leakwords.example.txt and fill it in" >&2
  exit 2
fi

PAT=$(grep -vE '^\s*(#|$)' "$WORDS" | paste -sd'|' -)
[ -z "$PAT" ] && { echo "wordlist is empty" >&2; exit 2; }

# -i is not optional. A case-sensitive scan misses a name written in another
# case, and still reports CLEAN.
if grep -rInEi "$PAT" "$ROOT" \
     --exclude-dir=.git --exclude-dir=node_modules \
     --exclude="$(basename "$WORDS")" --exclude="$(basename "$0")" 2>/dev/null; then
  echo
  echo "LEAK CHECK FAILED — the lines above must be cleared before publishing."
  exit 1
fi

echo "leak check clean ($(echo "$PAT" | tr '|' '\n' | wc -l | tr -d ' ') patterns, case-insensitive)"

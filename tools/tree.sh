#!/bin/bash
# usage: tree.sh owner/repo [grep-pattern]
r="$1"; p="${2:-.}"
echo "== $r  licence=$(gh api "repos/$r" -q '.license.spdx_id' 2>&1)"
gh api "repos/$r/git/trees/HEAD?recursive=1" -q '.tree[]|select(.type=="blob")|"\(.size)\t\(.path)"' 2>&1 | grep -iE "$p" | head -${3:-60}

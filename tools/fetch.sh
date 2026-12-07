#!/bin/bash
# usage: fetch.sh name owner/repo path...   (downloads raw files into raw/claims/name/, no execution)
n="$1"; r="$2"; shift 2
d=/home/frost/dcc/raw/claims/$n; mkdir -p "$d"
for p in "$@"; do
  out="$d/$(echo "$p" | tr '/' '__')"
  nice -n 19 curl -sfL --max-filesize 5000000 -o "$out" "https://raw.githubusercontent.com/$r/HEAD/$p" && echo "ok $(stat -c%s "$out") $out" || echo "FAIL $p"
done

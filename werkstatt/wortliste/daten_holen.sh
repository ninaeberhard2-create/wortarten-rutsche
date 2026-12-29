#!/bin/sh
# Holt die Wörterbuch-Daten (RosaeNLG, CC BY-SA 4.0) und wordfreq. Einmal pro neuer Umgebung ausführen.
set -e
cd "$(dirname "$0")"
mkdir -p data && cd data
for p in german-verbs-dict german-adjectives-dict german-words-dict; do
  npm pack "$p@3.3.0" --silent >/dev/null
  mkdir -p "$p-3.3.0" && tar xzf "$p-3.3.0.tgz" -C "$p-3.3.0"
done
pip install -q --break-system-packages wordfreq
echo "Daten liegen in wortliste/data"

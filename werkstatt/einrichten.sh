#!/bin/sh
# Legt die Arbeitsordner an, die die Prüf- und Testskripte erwarten (/home/claude/...), als Verknüpfungen in dieses Repo.
set -e
W="$(cd "$(dirname "$0")" && pwd)"; R="$(dirname "$W")"
ln -sfn "$W/wortliste" /home/claude/lex
ln -sf "$W/spiel/wdata.js" /home/claude/wdata.js
mkdir -p /home/claude/wortarten-rutsche
ln -sf "$R/index.html" /home/claude/wortarten-rutsche/index.html
ln -sf "$R/lexikon.js" /home/claude/wortarten-rutsche/lexikon.js
ln -sf "$W/spiel/template.html" /home/claude/wortarten-rutsche/template.html
echo "Arbeitsordner verknüpft"

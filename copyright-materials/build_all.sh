#!/bin/bash
set -e

cd "$(dirname "$0")"

DOCS=(
  "宝宝成长管理系统软件用户手册"
  "宝宝成长管理系统软件设计说明书"
  "宝宝成长管理系统软件源程序"
)

for doc in "${DOCS[@]}"; do
  echo "Compiling ${doc}.tex"
  xelatex -interaction=nonstopmode "${doc}.tex" > /dev/null 2>&1
  xelatex -interaction=nonstopmode "${doc}.tex" > /dev/null 2>&1
done

echo "Done."

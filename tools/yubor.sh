#!/bin/bash
# Commit va push bir buyruqda: tools/yubor.sh "commit xabari" yo'l [yo'l…]
# Uzoqdagi shox oldinga ketgan bo'lsa (parallel ishchi), birlashtirib qayta yuboradi. Force push yo'q.
set -u
cd "$(git rev-parse --show-toplevel)" || exit 1
xabar=$1; shift
if [ $# -gt 0 ]; then git add -- "$@"; fi
git diff --cached --quiet || git commit -q -m "$xabar"
for i in 1 2 3 4; do
  if git push -q origin main 2>/dev/null; then echo "yuborildi: $(git log --oneline -1)"; exit 0; fi
  git fetch -q origin main && git merge -q --no-edit origin/main || { echo "KONFLIKT: qo'lda hal qiling"; git status --short | grep -E '^(UU|AA|DU|UD)'; exit 1; }
  sleep $((i*2))
done
echo "push bo'lmadi"; exit 1

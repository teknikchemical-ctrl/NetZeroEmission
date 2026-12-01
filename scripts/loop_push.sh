#!/usr/bin/env bash
# Commit semua perubahan, dorong ke cabang dev dan ke main (merge dahulu bila ditolak), ulangi hingga 4 kali.
# Pakai: bash scripts/loop_push.sh "pesan commit"
set -uo pipefail
cd "$(dirname "$0")/.."
MSG="${1:-Iterasi loop}"
BR=claude/nice-brahmagupta-vahrt8
git add -A
if ! git diff --cached --quiet; then
  git commit -q -m "$MSG

Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PGsb2p8mgCXKhA8vns2g9j" || true
fi
for i in 1 2 3 4; do
  git fetch -q origin main "$BR" 2>/dev/null || true
  git merge --no-edit origin/main >/dev/null 2>&1 || { echo "konflik merge main (cek manual)"; git merge --abort 2>/dev/null; }
  ok1=0; ok2=0
  git push -q -u origin "$BR" 2>/dev/null && ok1=1
  git push -q origin HEAD:main 2>/dev/null && ok2=1
  if [ $ok1 = 1 ] && [ $ok2 = 1 ]; then echo "push OK (dev dan main) percobaan $i"; git log --oneline -1; exit 0; fi
  sleep $((i*4))
done
echo "PUSH GAGAL setelah 4 percobaan"; exit 1

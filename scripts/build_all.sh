#!/usr/bin/env bash
# Rakit ulang workbook LATEST dari awal: base + patch register (14..23 berurutan) + inventaris + rakit + catatan.
# Pakai: bash scripts/build_all.sh   (jalankan dari akar repo)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p /tmp/claude-0/alltxt
git show 41dafa7:Indonesia_NZE_Data_Grafik_v2_LATEST.xlsx > /tmp/claude-0/base_model.xlsx
for s in 14_log_lca_biodiesel 15_patch_phasedown_audit 16_log_codex_branch 17_log_main_uploads 18_log_codex_batch23 22_log_bacaan_ulang 23_log_fa55639_dan_salinan; do
  python3 scripts/$s.py /tmp/claude-0/base_model.xlsx >/dev/null
done
# patch tambahan dari loop: berkas scripts/patch_loop_*.py (urut nama) dijalankan setelah 23
for p in $(ls scripts/patch_loop_*.py 2>/dev/null | sort); do python3 "$p" /tmp/claude-0/base_model.xlsx >/dev/null; done
python3 scripts/19_inventaris_sumber.py >/dev/null
python3 scripts/20_catatan_sumber.py >/dev/null
python3 scripts/13_assemble_model.py /home/user/NetZeroEmission/Indonesia_NZE_Data_Grafik_v2_LATEST.xlsx
python3 scripts/refresh_cache.py
python3 scripts/20_catatan_sumber.py | tail -1

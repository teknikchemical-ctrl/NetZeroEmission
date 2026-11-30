# scripts: pipeline pembangunan workbook (edit XML langsung, bukan simpan ulang LibreOffice atau openpyxl)

Urutan (tiap skrip memakai pustaka xlsxkit, modelkit, chartkit, src):
- 01 sampai 08: perbaikan grafik dan pane, pencatatan sumber, audit (lihat nama berkas).
- 09_build_model_B.py: Lembar 98 sampai 101 (B_Pendorong, B_Garis_Pembangunan, B_Garis_NZE, B_Selisih_Penyebab).
- 10_build_model_P.py: Lembar 102 dan 103 (P_Portofolio, G_Portofolio).
- 11_build_model_S.py: Lembar 104 sampai 121 (tujuh teknologi terbarukan, rekap, sepuluh aksi FOLU).
- 12_build_model_X.py: Lembar 122 sampai 127 (pensiun dini, CCS TJB, co-firing, B40, K_Studi, Q_Portofolio).
- 14_log_lca_biodiesel.py: catat LCA biodiesel ke register pada berkas base SEBELUM 13 dijalankan (`python3 scripts/14_log_lca_biodiesel.py /tmp/claude-0/base_model.xlsx`).
- 15_patch_phasedown_audit.py: tambah K142 sampai K146 dan perbarui audit rice cooker dan LPG pada berkas base SEBELUM 13.
- 16_log_codex_branch.py: catat 24 butir register (tiap angka diperiksa pada teks PDF atau CSV, mode `--strict`) dan K147 sampai K153 dari cabang codex, SEBELUM 13. Urutan base: `git show 41dafa7:Indonesia_NZE_Data_Grafik_v2_LATEST.xlsx > /tmp/claude-0/base_model.xlsx`, lalu 14, 15, 16, 13.
- 17_log_main_uploads.py: laporan iklim PLN 2024 dan artikel panas bumi 2023 (register 882 butir, K154 sampai K157), setelah 16 dan SEBELUM 13. Urutan base: 14, 15, 16, 17, lalu 13.
- 18_log_codex_batch23.py: batch 23 PDF dan data codex (register 897 butir, K158 sampai K162), setelah 17 dan SEBELUM 13. Urutan base: 14, 15, 16, 17, 18, lalu 13.
- 19_inventaris_sumber.py, 20_catatan_sumber.py: inventaris dan catatan per sumber (notes/, data/per_sumber). 21_build_data_sheets.py: lembar D_Sumber, D_Data_Struktur, G_Data_Sumber (dipanggil oleh 13). Urutan: patch 14 sampai 18, 19, 13, lalu 20.
- 22_log_bacaan_ulang.py: butir dan konflik dari pembacaan ulang sumber B dan C (register 916 butir, K164 sampai K166), setelah 18 dan SEBELUM 13. Urutan base: 14, 15, 16, 17, 18, 22, lalu 13.
- 23_log_fa55639_dan_salinan.py: commit codex fa55639, salinan EI dan Perpres 132/2024, tambahan Riau (register 929 butir, K167 sampai K171), setelah 22 dan SEBELUM 13. Urutan base: 14, 15, 16, 17, 18, 22, 23, lalu 19, 20, 13, 20.
- 24_build_kesimpulan.py: lembar K_Kesimpulan dan G_Kesimpulan (dipanggil oleh 13; memakai bar_chart_xml di chartkit).
- 13_assemble_model.py: merakit semuanya: `python3 scripts/13_assemble_model.py /path/Indonesia_NZE_Data_Grafik_v2_LATEST.xlsx`. Base: lihat baris pertama berkas (git show <commit>:...). LibreOffice hanya dipakai untuk MENGHITUNG nilai cache rumus (dua putaran); berkas tidak disimpan oleh LibreOffice.

Pustaka: `xlsxkit.py` (tambah lembar, grafik, Indeks lewat XML), `modelkit.py` (DSL lembar dan hitung cache), `chartkit.py` (grafik garis dengan area berarsir, label titik, sumbu sekunder), `src.py` (pencari sel sumber).
Alat uji: `audit_charts.py`, `render_charts_libreoffice.py`, `check_formulas_libreoffice.py`.

`verify_all_sources.py`: pencocokan semua angka register dengan teks PDF di sources/ (ekstrak teks ke /tmp/claude-0/alltxt dahulu dengan pdftotext; mencakup 27 dokumen).

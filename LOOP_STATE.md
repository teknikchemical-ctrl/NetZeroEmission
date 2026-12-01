# Keadaan loop otonom

Dimulai 1 Desember 2026. Aturan dan langkah: `LOOP_PROMPT.md`. Build: `bash scripts/build_all.sh`; QA: `python3 scripts/qa_scan.py`; push: `bash scripts/loop_push.sh "pesan"`.

## Fokus iterasi berikutnya
Iterasi 1: terapkan koreksi biaya CCS TJB (K147): ganti batas atas 92,6 dengan 72,4 USD per tCO2 untuk 13 Mt pada sumber data (D_Opsi_Solusi baris 205) lewat patch bernomor, bangun ulang, pastikan semua nilai turunan (C_Portofolio_2030, C_Solusi_2030, P_Portofolio, G_Per_Solusi, S_CCS_TJB, K_Kesimpulan) ikut terhitung ulang tanpa merusak grafik, catat sebelum dan sesudah. Jika sulit, catat rintangan teknis dan lanjut ke butir 2.

## Antrean celah (urut dampak terhadap penutupan selisih)
1. K147 koreksi biaya CCS TJB (terverifikasi pada ERIA Tabel 5.11 dan 5.12) dan rekonsiliasi tumpang tindih CCS dan pensiun TJB (cabang "pilih salah satu" di portofolio).
2. K158 rentang biaya pensiun dini 13,5 sampai 40 USD per tCO2 (ETP Ombilin 32; IESR Cirebon-1 31 sampai 40) di P_Portofolio dan S_Pensiun_Dini.
3. Efisiensi energi (102 Mt sisa CM1, terbesar): cari tabel SRN/POME, KESDM, ASEAN Energy Outlook, DEA katalog untuk kemajuan terbaru, biaya per tCO2, dan rincian enam program; selesaikan K151 (30 dibanding 31,87 Mt).
4. FOLU: bacaan mendalam Renops (Tabel 1, 2, 111, 133 sampai 146), BTR-1 Tabel 2-28 dan 2-29 (luas menurut aksi) menjadi pengurangan per aksi dengan faktor terpadu; perbarui kemajuan lama (gambut 2018, hutan tanaman 2017) dari data BRGM/KLHK publik.
5. Dokumen berkedalaman B yang paling berpengaruh: Riau bab ancaman dan RO, manual geospasial BRGM, Prabowo dan Dalimi (tabel emisi per unit), ETP (Bab 4 dan 9), IEEFA; catat angka baru dan konflik.
6. Pecah butir register yang masih bercampur menjadi satu angka per baris di D_Data_Struktur (mulai dari dokumen dengan nilai terbesar: RUPTL, ERIA, IEEFA, Fadiilah dan Dye, Renops).
7. Migas (WP-C): inventaris 1B2/1A1, metana, venting, gas suar per fasilitas dari sumber publik (Bank Dunia GGFR, IEA Methane Tracker, EI, KLH inventaris, BTR); catat sebagai celah bila tidak ada.
8. Pemeriksaan kedua otomatis: perluas `verify_all_sources.py` ke semua dokumen register baru dan laporkan butir yang tidak cocok; selesaikan ketidakcocokan.
9. Jalur listrik: padanan RUPTL dan GEM unit (CSV tim) untuk memperbaiki `B_Garis_Pembangunan` (Sumsel-1 600 dan 700 MW, Sumut-1 ditangguhkan, kandidat duplikasi Lumut Balai).
10. Opsi energi lain yang "kurang masukan" di A_Kesiapan_Solusi (LPG ke induksi: listrik per rumah tangga; kendaraan listrik; nuklir; angin; hidro): cari masukan bersumber.

## Perubahan angka judul
(belum ada)

## Log iterasi
(belum ada; setiap iterasi menambah satu baris: nomor, tanggal, apa yang ditelan, angka yang berubah, hasil QA, status push)

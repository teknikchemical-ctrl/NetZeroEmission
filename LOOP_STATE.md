# Keadaan loop otonom

Dimulai 1 Desember 2026. Aturan dan langkah: `LOOP_PROMPT.md`. Build: `bash scripts/build_all.sh`; QA: `python3 scripts/qa_scan.py`; push: `bash scripts/loop_push.sh "pesan"`.

## Fokus iterasi berikutnya
Iterasi 2: K158. Tampilkan biaya pensiun dini PLTU sebagai rentang (rendah 13,49 USD per tCO2 dari UMD/IESR via D_Energi_Potensi; tinggi 32 dari ETP/UNOPS Ombilin dan 31 sampai 40 dari IESR Cirebon-1) pada B1 dan B4: ubah masukan biaya tinggi di sumber data (cari sel yang diumpankan ke C_Portofolio_2030 untuk baris pensiun dini; pola sama dengan patch_loop_001_k147.py, yaitu ubah sel masukan di basis lewat patch bernomor lalu `scripts/refresh_cache.py` menyegarkan turunannya), pastikan biaya rendah tetap 13,49 dan biaya tinggi memakai nilai bersumber dengan label status E; catat sebelum dan sesudah (biaya tahunan tengah B1 dan B4) di LOOP_STATE bagian Perubahan angka judul; perbarui teks K_Kesimpulan butir 10 dan lembar S_Pensiun_Dini. Bila sel sumber tidak dapat ditemukan, catat rintangan dan lanjut ke butir 3 (efisiensi energi).

## Antrean celah (urut dampak terhadap penutupan selisih)
1. (SELESAI iterasi 1: koreksi K147) Tersisa: rekonsiliasi tumpang tindih CCS dan pensiun TJB (cabang "pilih salah satu" di portofolio; emisi aktual 12,2 Mt dari ERIA Tabel 4.1).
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
- Iterasi 1 (1 Des 2026), K147: batas atas biaya CCS TJB dua unit 13 Mt dari USD 92,6 ke 72,4 per tCO2 (D_Opsi_Solusi E205). Sebelum: biaya tengah 78,15; biaya tahunan tengah USD 1.015,95 juta; jumlah biaya tahunan lapis B energi USD 8.478,79 juta (tanpa B7 USD 3,27 miliar). Sesudah: biaya tengah 68,05; USD 884,65 juta; USD 8.347,49 juta (tanpa B7 USD 3,14 miliar). Pengurangan emisi tidak berubah (13 Mt).

## Log iterasi
- Iterasi 1 (1 Des 2026): ditelan: tidak ada dorongan baru dari tim atau main. Dikerjakan: patch_loop_001_k147 dan alat baru `scripts/refresh_cache.py` (menyegarkan nilai cache rumus pada lembar basis; 35 sel di 6 lembar berubah, tanpa menyentuh sel boolean atau error). Hitungan dokumen distinct pada D_Register_Sumber menurut rumus LibreOffice adalah 60 (bukan 61 yang tertulis di catatan; rumus yang benar). QA: lembar=133 grafik=278, error non-NA 0, tanda pisah 0, 9 dari 9 uji. Push: lihat komit.
(setiap iterasi menambah satu baris: nomor, tanggal, apa yang ditelan, angka yang berubah, hasil QA, status push)

# Log penelanan cabang `research/nze-data-handoff` (commit 7139bd6)

Tanggal penelanan: 24 November 2026. Cabang tim dibuat dari commit lama ce2d199 (sebelum model), sehingga tidak digabung utuh (akan menghidupkan kembali berkas xlsx lama). Yang dilakukan adalah impor selektif, pencatatan, dan pemeriksaan silang.

## 1. Yang diimpor
| Isi | Lokasi di repo | Catatan |
|---|---|---|
| Catatan serah terima, cek arsip, ringkasan riset | `SERAH_TERIMA_RISET_TIM_2026-11-24.md`, `CEK_ARSIP_SUMBER_2026-11-24.md`, `RESEARCH_NZE_2026-11-24.md` | Berkas tim, tidak diubah |
| Templat terisi tim | `templates/TEMPLATE_Catat_Data_terisi_codex.xlsx` | Templat kosong milik kami tetap `TEMPLATE_Catat_Data.xlsx` |
| 34 makalah kebijakan, hukum, pasar karbon, FOLU, nuklir, JETP | `papers/` | Semua dibaca (teks diekstrak) |
| 9 PDF sumber yang sebelumnya hanya berupa transkripsi | `sources/` | IEEFA, ERIA, Zain, Zahari, Hilmiyati, Sijabat, Murdiyarso, Hermudananto, Renops; 4 berkas lain identik (SHA-256) dengan yang sudah ada dan dilewati |
| Dua CSV penulis Squire | `sources/2024_Squire-dkk_*.csv` | Deret emisi skenario dan biomassa per provinsi |

## 2. Pemeriksaan silang (angka register terhadap PDF asli)
`scripts/verify_all_sources.py` kini mencakup 27 dokumen. Dari sekitar 700 butir berangka yang dapat diperiksa, hanya 5 tidak ditemukan sebagai teks: tabel gambar Cahyo (2), tabel gambar Sijabat (2; dibaca mata langsung dari gambar dan cocok: 1,36; 1,97; 0,0947; 0,0561; 0,0474), satu nilai turunan TIMES (873), satu turunan ERIA (131,3 = 1.706,7 dibagi 13). Tidak ada nilai register yang salah.

## 3. Yang baru dicatat ke model
- Register D_Register_Sumber: 842 menjadi 866 butir, 29 menjadi 43 dokumen (skrip `scripts/16_log_codex_branch.py`; tiap angka diperiksa terhadap teks PDF atau CSV sebelum ditulis, mode `--strict`).
- K_Konflik K147 sampai K153 (7 konflik baru), lihat bagian 4.
- S_Cofiring: deret skenario Squire 2030 dan pengurangan Rendah 14,19; Setara 40,96; Menengah 57,97; Tinggi 152,51 MtCO2 per tahun (sebelumnya hanya Rendah dan Tinggi). Jumlah 34 provinsi biomassa = 504,40 miliar MJ, cocok dengan 504,4 pada Tabel 1 (pasokan tervalidasi dua arah).
- S_CCS_TJB: emisi unit 5 dan 6 (9,404) terhadap tangkapan 13 Mt (rasio 1,38) dan biaya dikoreksi 63,7 sampai 72,4.

Dari 1.164 baris templat tim, 1.088 adalah transkripsi workbook lama (sudah ada), 55 baris CSV Squire (kini dicatat), 5 baris migas kosong (WP-C), selebihnya hitungan kecil yang sudah ada padanannya.

## 4. Temuan penting dari penelanan
1. **K147, kesalahan biaya CCS.** Rentang 63,7 sampai 92,6 USD per tCO2 dipakai untuk 13 Mt (dua unit). Menurut ERIA Tabel 5.11 dan 5.12, 92,6 adalah kasus SATU unit 6,5 Mt dengan pipa. Untuk dua unit 13 Mt: 63,7 (kapal dan pipa darat) sampai 72,4 (pipa). Dampak bila dikoreksi: biaya tahunan tinggi 1.204 menjadi 941 USD juta, biaya tengah 1.016 menjadi 885. Belum diubah pada tabel judul (D_Opsi_Solusi baris 205, C_Solusi_2030 H34, P_Portofolio); menunggu keputusan karena nilai berantai ke banyak lembar. Koreksi sudah tersedia sebagai sensitivitas di S_CCS_TJB.
2. **K150.** Tangkapan kotor ERIA 13 Mt lebih besar daripada emisi estimasi unit 5 dan 6 (9,404 Mt, Prabowo dan Dalimi dari GEM). Asumsi pemanfaatan dan bahan bakar perlu diseragamkan sebelum 13 Mt dipakai sebagai pengurangan.
3. **K148.** Emisi PLTU 2030: Squire BAU 369,5 lebih tinggi dari RUPTL 354 (RE Base) dan 348 (ARED).
4. **K149.** Biaya restorasi gambut: Renops 2025 sampai 2030 USD 400 per ha dibanding Rossita dan Boer swasta USD 584 sampai 670 per ha (cakupan biaya berbeda).
5. **K151 sampai K153**: efisiensi 30 dibanding 31,87 Mt; ketidakkonsistenan internal makalah Prabowo dan Dalimi (12.645 dibanding 14.545 MW); tiga batas biaya mangrove (USD 1.524; 1.870; 3.863 per ha).
6. Temuan lama yang dikonfirmasi tim: B40 tersirat 2,658 kg per liter B100 (sudah ada di D_Solusi_Kuantif baris 68); TJB unit 5 dan 6 beririsan dengan pensiun dini (sudah ada di S_CCS_TJB).

## 5. Pernyataan tim yang tidak dapat dipenuhi dari repo ini
- Nomor baris yang dirujuk tim (mis. D_Register_Sumber baris 474 atau D_Opsi_Solusi baris 172) merujuk workbook lama; nomor di workbook terbaru berbeda. Gunakan nama butir, bukan nomor baris.
- Tim tidak menemukan butir 742 sampai 836 dan K125 sampai K141; semuanya ada di workbook terbaru (register 866 butir).
- Akses ESDM, UNFCCC, SKK Migas, GEM masih HTTP 403 bagi tim. Verifikasi resmi migas dan proyek EBT, serta pemeriksaan kedua 20 persen, masih tertunda (WP-C, WP-D, WP-M).

## 6. Usulan pengembangan berikutnya
1. Putuskan koreksi K147 (disarankan: ubah batas atas menjadi 72,4 dan hitung ulang seluruh rantai biaya).
2. Pisahkan cabang portofolio pensiun dini unit TJB 5 dan 6 dibanding retrofit CCS agar tidak dihitung ganda (K150).
3. Rekonsiliasi pengurangan CM2 FOLU per aksi dengan luas BTR-1 Tabel 2-28 dan 2-29 (luas CM1 ke CM2 sudah ada di D_Solusi_Resmi); sisa FOLU CM2 resmi 32,8 sampai 101,4 Mt tanpa alokasi aksi.
4. Selaraskan efisiensi: dapatkan tabel SRN dan POME ESDM untuk menjelaskan 30 dan 31,87 Mt (K151).
5. Baca 34 makalah di `papers/` untuk sembilan butir kebijakan yang masih tidak numerik; hanya angka bersumber yang dicatat (tidak ada angka baru yang dijumlahkan dengan CM1 atau CM2).
6. Migas (WP-C): lima baris masih kosong; tidak ada data bersumber untuk metana, venting, dan CCS migas.

## 7. Tambahan: tiga unggahan baru di `main` (24 November 2026)
Saat penelanan berlangsung, `main` menerima tiga PDF. Semuanya dipindah ke `sources/`, dibaca, dan dicatat (skrip `scripts/17_log_main_uploads.py`, register 866 menjadi 882 butir, 43 menjadi 45 dokumen, K154 sampai K157).
- **Laporan pengungkapan iklim PLN 2024 (IFRS S2)**, `sources/2025_PLN_Laporan-Pengungkapan-Iklim-2024.pdf` (82 halaman): emisi PLN menurut lingkup (276,56 Mt; PLTU milik PLN 125,1 Mt), jalur ARED (puncak 326 Mt pada 2030, nol pada 2060, tanpa pensiun dini), realisasi pengurangan 2024 (12,7 Mt; co-firing 1,8 Mt), konsumsi biomassa 1,62 juta ton, penundaan RUPTL EBT (25 persen dari 5,09 GW), studi CCS Indramayu 6,3 Mt per tahun pada 2040. Jalur ARED 326 Mt (2030) menambah satu titik pada K148 (RUPTL ARED 348, RE Base 354, Squire BAU 369,5).
- **Lanskap panas bumi Indonesia 2023 (Pambudi dan Ulfa 2024)**: potensi 29,5 GW, terpasang 2.356 MW (sekitar 8 persen), tambahan 2018 sampai 2022 sekitar 104 MW per tahun (AC); data laju historis untuk B6 panas bumi 3 GW.
- **Pensiun dini PLTU (Fadiilah dan Dye)**: salinan lain makalah yang sudah ada (teks sama, 54.761 karakter; 93,52 dan 14.310 cocok); disimpan sebagai `..._salinan_unggahan_main.pdf`, tidak dicatat ulang.

Cek silang bermanfaat: PLN melaporkan co-firing 1,8 MtCO2 (2024), sebanding dengan 1,57 Mt hasil S_Cofiring (14,3 persen kali target 11 Mt). Angka 44,1 Mt untuk Jawa 9 dan 10 di teks PLN tidak konsisten dengan totalnya (13,9) dan tidak dipakai (K157).

## 8. Tambahan: commit 07379a1 (batch 23 PDF, data padanan, lanjutan riset)
Diimpor: `CEK_BATCH_23_PDF`, `CEK_REFERENSI_NZE`, `LANJUTAN_RISET_PRIORITAS`, `data/` (padanan PLTU RUPTL dan GEM 18 unit, captive 7 unit, pipeline EBT 882 baris), 8 makalah di `papers/`, serta di `sources/`: laporan ETP/UNOPS 2023, CSV kompensasi 32 aset, Sugito (CCS), Usman (penyimpanan), Fitriana 2024 dan 2026, Cahyo (salinan), dan dua CSV OWID. Sembilan unggahan duplikat tidak dibawa. Dicatat lewat `scripts/18_log_codex_batch23.py` (register 882 menjadi 897 butir, 45 menjadi 55 dokumen, K158 sampai K162). Jumlah CSV kompensasi (11.757,36 dan 7.578,96) dan angka OWID dicek langsung; tabel gambar Cahyo dibaca mata (cocok dengan catatan tim).

Temuan baru:
1. **Biaya pensiun dini kemungkinan terlalu rendah (K158).** Model memakai USD 13,49 per tCO2 (UMD/IESR). ETP/UNOPS memberi USD 32 per tCO2e untuk Ombilin (140,8 juta per 4,4 Mt, 2,37 kali biaya model) dan IESR Cirebon-1 31 sampai 40. Kompensasi aset saja, belum biaya pengganti. Disarankan memakai rentang 13,5 sampai 40 pada B1 dan B4; belum diubah di judul.
2. **CCS (K159).** Biaya tangkap Sugito 51,8 USD per t (hanya tangkap, penalti daya 30,8 persen) dibanding komponen tangkap ERIA 30,5. Biaya per ton dihindari untuk Tanjung Jati B masih terbuka.
3. **K150 dipertajam.** Tanpa margin desain, tangkapan bruto ERIA 11,83 Mt, masih 1,26 kali emisi estimasi unit 5 dan 6 (9,404 Mt).
4. **Penyimpanan (K160)** dan **listrik 2060 (K161)**: Usman 680,57 Gt dibanding 572,77 Gt di workbook (kemungkinan tumpang tindih); Fitriana BAU 544 dan NZE 60 MtCO2 per tahun untuk pembangkitan saja.
5. Peringatan metode: Bhakti dkk. (ANFIS, akurasi 93,5 persen) tidak dipakai; konsisten dengan aturan tanpa proyeksi buatan sendiri.
6. Data padanan RUPTL-GEM menunjukkan Sumsel-1 600 MW (RUPTL) dibanding 700 MW (GEM) dan Sumut-1 ditangguhkan; berguna untuk garis dasar (B_Garis_Pembangunan), belum diproses lebih lanjut.

## 9. Pengembangan lembar data dan catatan per sumber (24 November 2026)
- **Induk sumber** (`D_Sumber`, Lembar 129): 86 sumber (84 berkas dan 2 sumber tanpa berkas); setelah pembacaan ulang (bagian 10): A 46, B 37, C 3, 2 berkas duplikat isi. Catatan per sumber di `notes/sumber`, data register per sumber di `data/per_sumber` (lihat `notes/README.md`).
- **Data terstruktur** (`D_Data_Struktur`, Lembar 130): 548 angka satu per baris (Squire, OWID, ETP 32 aset, pipeline EBT RUPTL menurut jenis dan tahun COD, PLN, titik pembanding studi lain). Pemecahan 897 butir register yang masih bercampur dilakukan bertahap.
- **Grafik** (`G_Data_Sumber`, Lembar 131): 13 grafik garis berlabel: skenario co-firing dan pengurangannya terhadap BAU (berarsir), jalur ARED PLN, emisi dan realisasi pengurangan PLN, pembangkitan dan intensitas listrik nasional, produksi dan konsumsi migas, kompensasi pensiun ETP, tambahan kapasitas terbarukan RUPTL (RE Base dan ARED, berarsir; menurut teknologi), dan pembanding jalur emisi listrik antar studi.
- **Temuan baru K163:** pipeline proyek RUPTL memberi PLTS 4.679 MW (RE Base) dan 7.912 MW (ARED) pada 2025 sampai 2030, sedangkan agregat tercatat tim 2.596 dan 5.046 MW; perlu ditelusuri.
- Keterbatasan jujur: 23 sumber berkedalaman B dan 17 berkedalaman C belum dibaca penuh (di antaranya Riau 115 hlm., manual geospasial 68 hlm., Renops sebagian).

## 10. Pembacaan ulang sumber berkedalaman B dan C (24 November 2026)
Atas pertanyaan "sudah baca semua?": sebelumnya belum. Kini 37 sumber (23 B dan 14 C sebelumnya) dibaca ulang: abstrak, kesimpulan, dan kalimat berangka; Riau (115 hlm.) dan manual geospasial (68 hlm.) dibaca daftar isi, tabel kunci, bagian kritik dan rekomendasi atau indeks. Temuan per sumber ada di bagian "Temuan pembacaan ulang" pada `notes/sumber/Sxxx.md`. Masih belum dibaca bab demi bab: sumber B (kedalaman abstrak, kesimpulan, kalimat berangka), terutama Riau (bab ancaman dan analisis RO), manual geospasial (bab teknis), dan Renops (sebagian). Tiga sumber tetap C: kamus OWID dan dua sumber tanpa berkas.

Register 897 menjadi 916 butir (59 dokumen), K164 sampai K166 (`scripts/22_log_bacaan_ulang.py`, setiap angka diperiksa pada teks PDF). Temuan baru yang berguna:
1. **Skala LPG ke induksi** (jalan peta DEN via Nasir dan Bengi): 8,1 juta (2025), 28,2 juta (2035), 46,6 juta rumah tangga (2050), disertai sasaran pengurangan 231,2; 388; 1.043,8 MtCO2e dan skala kendaraan listrik, jaringan gas, biofuel. Mengisi satu dari dua masukan yang kurang (listrik induksi per rumah tangga masih kosong).
2. **K163 mengecil.** RUPTL menambah 69,5 GW (EBT 42,6; penyimpanan 10,3; fosil 16,6) dengan surya 17,1; hidro 11,7; angin 7,2; panas bumi 5,2 GW (Kanugraha), mendekati total pipeline (PLTS 17,6; PLTB 7,8; panas bumi 5,3 GW). Selisih terhadap agregat 2025 sampai 2030 kemungkinan perbedaan periode, bukan salah data.
3. **Armada PLTU menurut teknologi** (Prabowo dan Dalimi): subkritis 28.675 MW (39 persen), superkritis 14.545 MW, ultra-superkritis 10.121 MW; 20 unit hampir seperempat emisi (mendukung pendekatan pensiun terarah).
4. **Peta aksi FOLU Riau**: 1,595 Mha di lanskap Kampar-Kerumutan (27,95 persen target Renja Riau); terbesar tata air gambut 781 ribu ha dan pencegahan deforestasi gambut 455 ribu ha.
5. **Konflik baru**: potensi panas bumi 29,5 dibanding 23,9 GW (K164); deforestasi 7,27 dibanding jumlah komponen 10,47 Mha (K165); emisi 1984 teks 1,18 dibanding gambar 1,08 Gt (K166); Cirata 145 MW dibanding 16 MW pada satu artikel hukum.
6. **Tidak dipakai**: potensi pasar karbon USD 300 miliar per tahun, Rp117 triliun subsidi, akurasi ANFIS 93,5 persen (tanpa dasar primer atau metrik jelas).
7. Sumber hukum, kebijakan, dan kelembagaan (Amalia, Malik, Syuryansyah, Contesting, perspektif multipihak, Discourse, partisipasi masyarakat, buku bab, esai Pertamina, logam tanah jarang) tidak memuat data teknis untuk model; berguna sebagai konteks kelembagaan.

## 11. Commit codex fa55639 (data operasi TJB, ETP, B40, gas suar) dan salinan pihak ketiga (24 November 2026)
Diimpor: `RISET_PLTU_CCS_DAN_BASELINE_LISTRIK`, `RISET_B40_DAN_GAS_SUAR`, `data/PADANAN_PENSIUN_PLTU_ETP_FADIILAH.csv`, serta perubahan `SERAH_TERIMA` dan `LANJUTAN_RISET`. Semua dibaca penuh dan setiap angka diperiksa pada sumbernya (skrip `scripts/23_log_fa55639_dan_salinan.py`, register 916 menjadi 929 butir, 59 menjadi 61 dokumen, K167 sampai K171):
- ERIA Tabel 4.1 (gambar, dibaca langsung): TJB 5 dan 6 aktual 14.294 GWh dan 12,2 MtCO2 (5,8 + 6,4), batubara 6,7 juta ton, intensitas 0,854 tCO2 per MWh. **Ini menyelesaikan sebagian K150:** emisi aktual 12,2 Mt sejalan dengan desain ERIA (13 Mt; 11,83 tanpa margin; rasio 0,97), sedangkan estimasi GEM 9,404 Mt (Prabowo dan Dalimi) yang lebih rendah. Koreksi terhadap catatan saya sebelumnya: selisih bukan indikasi ERIA berlebih; K167 mencatatnya.
- Biaya CCS: total ERIA rute A USD 20.687,2 juta dan rute B 23.525,5 juta dibagi 13 Mt x 25 tahun mereplikasi 63,7 dan 72,4 per ton; biaya levelized (7,42 dan 9,47 sen per kWh) tersirat pembilang USD 27,95 dan 35,67 miliar yang lebih besar dari total biaya tak didiskonto (K170, belum bisa direplikasi). Kebutuhan pompa dan penukar panas (Tabel 4.6, 4.10) baru memberi penalti energi parsial.
- ETP: kompensasi enam kelompok aset yang beririsan dengan enam stasiun Fadiilah dan Dye USD 2.474,27 juta (nilai kini USD 1.701,41 juta; tiga baris bernilai nol); cakupan sebagian unit (25 unit GEM 14.420 MW dibanding 14.310 MW), sehingga tidak boleh dibagi dengan 93,52 Mt. Kapasitas Paiton 5 dan 6 berbeda (1.220; 1.320; 1.519 MW; K168), Suralaya 1 sampai 4 dan 5 sampai 7 tertukar (K169), Lumut Balai 110 MW eksisting dan 55 MW Unit 2 pipeline (kandidat duplikasi, K171). Padanan baru tersedia di `S_Pensiun_Dini`.
- RUPTL 2030: perbedaan ARED dan RE Base (EBT +7,899 TWh; gas -5,703; batubara -2,825; impor +0,631; emisi 354 menjadi 348 Mt; intensitas 0,756 dan 0,743) sudah ada di `D_RUPTL` Tabel 82.E dan cocok.
- B40 dan gas suar: seri Indonesia dari Energy Institute Statistical Review 2026 (salinan olahan pihak ketiga, commit 4803eba) saya unduh dan cocokkan: biofuel produksi 515,2 dan konsumsi 440,3 PJ (2025); gas suar 0,866 miliar m3 dan 1,749 MtCO2 (2025). Seri 2015 sampai 2025 disimpan di `sources/2026_EI_Indonesia_biofuel-dan-gas-suar_2015-2025.csv` (Grafik 131.14 dan 131.15; data migas pertama dengan sumber). Perpres 132/2024 Pasal 18 dan 19 (OCR pihak ketiga) saya unduh dan baca: dana menutup selisih HIP solar dan HIP biodiesel, bayar tiap tiga bulan, dibatasi Komite Pengarah (`sources/2024_Perpres-132-2024_OCR-pihak-ketiga.md`). Kedua sumber itu salinan pihak ketiga, belum dicocokkan dengan publikasi asli.
- Dari bacaan lebih dalam atas kajian Riau: tutupan hutan alam Kampar turun dari 690.612 ha (1982) ke 345.368 ha (2022) dan Kerumutan dari 1.162.335 ke 310.852 ha; usulan tambahan 253.221 ha ke Renja Riau (RO 7 terbesar); sasaran FOLU -140 Mt (2030) dan -304 Mt (2050). Grafik 131.16.
- Yang belum selesai (tetap data primer): selisih HIP per bulan, volume terbayar, intensitas siklus hidup B40, inventaris gas suar per fasilitas, penalti energi CCS lengkap, PPA dan FID proyek.

## 12. Lembar kesimpulan dan grafik perbandingan (30 November 2026)
Atas permintaan: model yang merinci kesimpulan utama, grafik batang perbandingan solusi, pensiun PLTU (energi berkurang, CO2 dihilangkan, kontribusi terhadap selisih), dan garis waktu mitigasi yang terlambat.
- `K_Kesimpulan` (Lembar 132, tab ketiga): 12 kesimpulan yang dihitung otomatis dari model (angka berubah bila masukan berubah) dan 12 angka kunci, masing-masing dengan batas klaim.
- `G_Kesimpulan` (Lembar 133, tab keempat): 10 grafik. Batang (atas permintaan): 133.1 solusi energi, 133.2 solusi FOLU, 133.3 persen selisih tertutup menurut tahap, 133.4 pensiun dini PLTU menurut jalur (energi batubara berkurang dalam TWh dan CO2 dihilangkan dalam MtCO2), 133.5 kontribusi terhadap selisih energi (bruto dan netto bila diganti gas), 133.6 pensiun dini dibanding CCS, panas bumi, surya, gas suar, 133.7 mitigasi CM1 yang terlambat (diharapkan, terkirim, sisa). Garis waktu: 133.8 co-firing (realisasi PLN 2022 sampai 2024, target 2030, jalur kebutuhan, tertahan), 133.9 efisiensi (2026 sampai 2030), 133.10 kemajuan terhadap target menurut tahun data terakhir.
- Kesimpulan utama: selisih 2030 energi 239,1 dan FOLU 186,9 (426,0 MtCO2e). Pensiun dini enam PLTU menghilangkan 93,5 Mt (39 persen selisih energi bruto) dan mengurangi 83 TWh batubara (31 persen pembangkitan batubara ARED 2030); bila energi itu diganti gas, netto 52,1 Mt (22 persen); bila diganti surya dibutuhkan sekitar 46 GW. Jalur phase-down 2060, 2050, 2045 memberi 19, 26, 31 persen; JETP skenario utama 0. Sisa CM1 yang tertunda 157 sampai 207 Mt (efisiensi 102 terbesar), sehingga selisih nyata indikatif 591 sampai 641 Mt. Co-firing butuh kenaikan 1,5 Mt per tahun (sekitar 2,2 kali laju terakhir); bila tertahan pada realisasi 2024, sisa 9,2 Mt.
- Batas: garis kebutuhan adalah interpolasi lurus antara dua titik bersumber dan garis tertahan mempertahankan nilai terakhir; keduanya hitungan sederhana, bukan prakiraan. Pengganti energi (nol emisi atau gas) adalah asumsi (A). Kemajuan pelaksanaan memakai data terakhir yang berbeda tahun (2017 sampai 2026). Biaya CCS (K147) dan pensiun dini (K158) belum dikoreksi di tabel judul.

## 13. Penyempurnaan tampilan (30 November 2026)
- Semua lembar bikinan model (B_, P_, G_, S_, K_, D_ baru) kini bergaya seperti lembar asli: A1 spanduk hitam, A2 deskripsi dan A3 temuan utama digabung melintasi kolom dengan tinggi sesuai isi (sebelumnya satu baris panjang yang meluber), tinggi baris otomatis untuk sel teks berlipat, catatan digabung melintasi kolom, dan pengaturan cetak lanskap muat satu halaman lebar.
- K_Kesimpulan ditata ulang (kolom nomor sempit, kesimpulan lebar), perbaikan tautan temuan utama G_Kesimpulan (sebelumnya menampilkan teks), tanpa tanda pisah panjang, tanpa error rumus selain celah #N/A grafik yang disengaja.

## 14. Loop otonom, iterasi 1 (1 Desember 2026): koreksi K147 diterapkan
Biaya CCS Tanjung Jati B untuk dua unit 13 Mt: batas atas diubah dari USD 92,6 (kasus satu unit 6,5 Mt) ke 72,4 per tCO2 (ERIA Tabel 5.12); rentang menjadi 63,7 sampai 72,4. Biaya tahunan tengah turun dari USD 1.015,95 ke 884,65 juta; jumlah biaya tahunan lapis B energi dari USD 8.478,79 ke 8.347,49 juta (tanpa surya sisa dari 3,27 ke 3,14 miliar). Pengurangan emisi tetap 13 Mt. Alat baru `scripts/refresh_cache.py` menyegarkan nilai cache rumus pada lembar basis tanpa menyimpan ulang lewat LibreOffice.

## 15. Loop otonom, iterasi 2 (1 Desember 2026)
- **Telan komit codex 74bf2fe** (25 November): tiga catatan (perbandingan pensiun dan CCS Tanjung Jati B, listrik pengganti, captive CITRA) dan CSV CITRA. Hitungan inti saya hitung ulang dan cocok: biaya tahunan setara CCS pada diskonto 10 persen (rute A 25 tahun USD 1.230,0 juta; B 1.569,3), biaya per tCO2 DIHINDARI USD 106,1 sampai 160,4 (jauh di atas 63,7 sampai 72,4 per tCO2 tertangkap tanpa diskonto), ambang intensitas listrik pengganti 0,043 (p = 0) dan 0,113 tCO2 per MWh (p = 1). Pada emisi langsung, CCS menghindari lebih banyak CO2 (10,6 sampai 11,6 Mt) daripada pensiun dengan pengganti gas (7,04 Mt); pensiun unggul hanya bila pengganti hampir nol emisi. CITRA KIEC hybrid (cap 35 persen): +USD 6,602 juta per tahun untuk 649.985 t CO2 lebih rendah = USD 10,16 per t.
- **K158 diterapkan:** biaya tinggi pensiun dini 32 USD per tCO2 (ETP Ombilin 140,8 / 4,4); biaya tahunan tengah B1 485,6 menjadi 818,8 dan B4 775,9 menjadi 1.308,3 USD juta; lapis B energi USD 8.347 menjadi 9.213 juta (tanpa surya sisa 3,14 menjadi 4,01 miliar).

# 17 — Instrumen Penelitian (Validasi Ahli & Uji Coba)

Instrumen untuk tahap **Implementation** dan **Evaluation** (ADDIE). Semua file siap cetak ada di folder [`instrumen/`](../instrumen/).

| No | File | Untuk | Isi |
|---|---|---|---|
| 01 | `01_Lembar_Validasi_Ahli_Materi.docx` | Dosen/guru matematika | 20 butir (kelayakan isi 8, penyajian 7, bahasa 3, beban kognitif 2), skala 1–5, saran, kesimpulan |
| 02 | `02_Lembar_Validasi_Ahli_Media.docx` | Ahli media | 20 butir (tampilan 6, fungsi & navigasi 7, interaktivitas 4, kemanfaatan 3), skala 1–5 |
| 03 | `03_Angket_Beban_Kognitif_Siswa.docx` | Siswa | Skala Paas 1–9 + 10 butir beban intrinsik/ekstrinsik/germane (adaptasi Leppink dkk., 2013) + pertanyaan terbuka |
| 04 | `04_Angket_Kepraktisan_SUS_Siswa.docx` | Siswa | System Usability Scale (10 butir) + 10 butir respons terhadap fitur RelaFun |
| 05 | `05_Soal_Pretest_Posttest.docx` | Siswa | Paket A (pretest) dan Paket B (posttest) setara: 10 PG + 2 uraian literasi, 30 menit |
| 06 | `06_Kisi_Kunci_Rubrik_Pretest_Posttest.docx` | Peneliti/guru | Kisi-kisi (indikator, level kognitif, kode wawancara), kunci & pembahasan PG, kunci & rubrik uraian 0–4 |
| 07 | `07_Protokol_Uji_Coba_dan_Persetujuan.docx` | Peneliti | Tahapan uji coba, persiapan, jadwal 2 × 80 menit, lembar observasi uji perorangan (think-aloud), surat persetujuan orang tua/wali |
| 08 | `08_Analisis_Hasil_Uji_Coba.xlsx` | Peneliti | Lembar isian dengan rumus otomatis: persentase kelayakan, rata-rata IL/EL/GL, skor SUS, nilai tes, N-gain |
| 09 | `09_Soal_Mathematical_Literacy.docx` | Siswa | **Instrumen Mathematical Literacy (revisi sesuai evaluasi dosen)**: 4 soal uraian (Reasoning, Formulate, Employ, Interpret), teks soal sama dengan lembar soal asli, kotak jawaban per soal, 40 menit |
| 10 | `10_Kisi_Kunci_Penskoran_Mathematical_Literacy.docx` | Peneliti/dosen | Hasil evaluasi dosen + tindak lanjut; kisi-kisi (indikator kompetensi, indikator soal, level kognitif); kunci jawaban dengan **langkah penyelesaian, alasan/kesimpulan, dan penskoran bertahap** (10 per soal, total 40) |
| 11 | `11_Hasil_Uji_Coba_Skoring_S01.docx` | Peneliti | Hasil uji coba pada siswa yang sama dengan narasumber wawancara (S01): jawaban asli, skor per langkah (37/40, nilai 92,5), analisis kesulitan, beban kognitif, cara menyelesaikan, bantuan AI yang diperlukan, tempat foto/scan |
| 12 | `12_Protokol_Uji_Coba_RMT_dan_RMT_Aplikasi.docx` | Peneliti | **Uji coba tugas dosen (2 siswa)**: desain S-A (RMT) vs S-B (RMT + RelaFun), kriteria siswa, jadwal (pretest → 2 × 40 menit + angket → posttest), persiapan, aturan tes, lembar observasi per pertemuan, surat persetujuan orang tua/wali |
| 13 | `13_Rencana_Pembelajaran_RMT_2_Pertemuan.docx` | Peneliti | Prinsip mediasi RMT, pertanyaan mediasi baku per tahap, langkah menit demi menit pertemuan 1 (Soal 2 & 3) dan 2 (Soal 1 & 4) dengan kolom S-A/S-B, lampiran lembar kerja RMT |
| 14 | `14_Soal_Posttest_Mathematical_Literacy.docx` | Siswa | Posttest ML: 4 soal **setara** dengan 09 (indikator & struktur sama, konteks dan angka berbeda), satu soal per halaman, 40 menit |
| 15 | `15_Kisi_Kunci_Penskoran_Posttest_ML.docx` | Peneliti | Tabel kesetaraan pretest–posttest, kisi-kisi, kunci dan penskoran bertahap (10 per soal), rumus nilai dan N-gain |
| 16 | `16_Angket_Beban_Kognitif_Per_Pertemuan.docx` | Siswa | Angket 03 versi **netral** ("pembelajaran hari ini", bukan "aplikasi") agar sama untuk S-A dan S-B: Paas 1–9 + IL/EL/GL (10 butir) + 2 pertanyaan terbuka; diisi 4 kali |
| 17 | `17_Analisis_RMT_dan_RMT_Aplikasi.xlsx` | Peneliti | Isi sel kuning: skor ML per soal (pre/post) dan angket per pertemuan → nilai, N-gain, kategori, IL/EL/GL, rata-rata, selisih S-B − S-A |

## Alur pemakaian

1. **Validasi ahli** → cetak 01 & 02, minta validator mencoba aplikasi lalu mengisi. Masukkan skor ke lembar *Validasi Materi*/*Validasi Media* di file 08. Layak diujicobakan bila P ≥ 61%.
2. **Revisi** aplikasi sesuai saran validator.
3. **Uji perorangan** (3 siswa) → lembar observasi di 07, angket 03 & 04.
4. **Uji kelompok kecil** (6–10 siswa) → jadwal di 07: pretest (05 Paket A) → belajar dengan RelaFun → posttest (05 Paket B) → angket 03 & 04. Nilai uraian dengan rubrik di 06.
5. Masukkan data ke file 08 (isi sel **kuning** saja) → hasil, kategori, dan N-gain terhitung otomatis.

## Uji coba tugas dosen: RMT vs RMT + aplikasi (instrumen 12–17)

Arahan dosen: 2 siswa, keduanya diajar peneliti; S-A dengan pendekatan RMT, S-B dengan RMT + RelaFun; 2 pertemuan;
pengukuran beban kognitif setiap pertemuan; pretest dan posttest Mathematical Literacy.

1. Pilih 2 siswa baru (bukan S01) dengan kemampuan awal setara; undi S-A/S-B; minta surat persetujuan (12 bagian H).
2. **Pretest**: 09 (40 menit, tanpa kalkulator/aplikasi). Nilai dengan 10.
3. **Pertemuan 1 dan 2** (40 menit): ikuti 13; isi lembar observasi (12 bagian G); 5 menit terakhir angket 16.
4. **Posttest**: 14 (40 menit). Nilai dengan 15.
5. Isi file 17 (sel kuning) → nilai, N-gain, IL/EL/GL, dan selisih kedua siswa terhitung otomatis.

Soal latihan di kedua pertemuan = 4 soal pretest (sama dengan soal di menu Asisten); posttest memakai soal setara
yang berbeda sehingga mengukur kemampuan memakai cara berpikir pada soal baru. Dengan 2 siswa, hasilnya deskriptif
(studi kasus), bukan uji statistik.

Sumber dokumen: `instrumen/skrip/make_uji_rmt.py` (HTML) → `instrumen/skrip/html_ke_docx.ps1` (Microsoft Word → .docx);
`instrumen/skrip/make_analisis_rmt.ps1` (Microsoft Excel → .xlsx).

## Teknik analisis

| Data | Rumus | Kategori |
|---|---|---|
| Validasi & respons | P = Σ skor ÷ Σ skor maksimal × 100% | > 80% sangat layak; > 60% layak; > 40% cukup; > 20% kurang; selebihnya tidak layak (adaptasi Riduwan, 2015) |
| Beban kognitif | IL = rata-rata B1–B3; EL = B4–B6; GL = B7–B10 (0–10); Paas 1–9 | EL diharapkan rendah, GL tinggi |
| Kepraktisan | SUS = (Σ(ganjil − 1) + Σ(5 − genap)) × 2,5 | ≥ 80,3 sangat baik; ≥ 68 baik; ≥ 51 cukup; < 51 kurang (Brooke, 1996; Sauro, 2011) |
| Hasil belajar | Nilai = skor ÷ 18 × 100; N-gain = (post − pre) ÷ (100 − pre) | ≥ 0,7 tinggi; ≥ 0,3 sedang; < 0,3 rendah (Hake, 1999) |

## Pemeriksaan yang sudah dilakukan

- Kunci 24 soal (Paket A & B) dihitung ulang dengan mesin hitung RelaFun: semua benar; soal rumus-dari-tabel hanya punya satu pilihan yang cocok.
- Tampilan dokumen diperiksa sebagai PDF hasil ekspor Microsoft Word (validasi materi, angket beban kognitif, soal).
- Rumus file 08 dihitung ulang dengan Microsoft Excel memakai data contoh dan dicocokkan dengan hitungan manual (persentase, IL/EL/GL, SUS, nilai, N-gain individu & kelas): **0 sel galat**, semua nilai sesuai.
- Kunci posttest (15) dihitung ulang di skrip pembuatnya (assert): 20.000 vs 24.000 dan titik impas 6 jam; 28.500 ≤ 30.000 (sisa 1.500); −8 × 2,5 + 95 = 75; g(20) = −20.000, impas di 30 gelas, minimal 31.
- Rumus file 17 diuji dengan data contoh di Microsoft Excel (46 sel: nilai, N-gain, kategori, IL/EL/GL, rata-rata, selisih) dan dicocokkan dengan hitungan manual: **0 sel galat**. Tampilan dokumen 12–16 diperiksa sebagai PDF hasil ekspor Word.

## Rujukan

- Brooke, J. (1996). SUS: A “quick and dirty” usability scale. Dalam P. W. Jordan dkk. (Ed.), *Usability Evaluation in Industry* (hlm. 189–194). Taylor & Francis.
- Hake, R. R. (1999). *Analyzing change/gain scores*. AERA-D.
- Leppink, J., Paas, F., Van der Vleuten, C. P. M., Van Gog, T., & Van Merriënboer, J. J. G. (2013). Development of an instrument for measuring different types of cognitive load. *Behavior Research Methods, 45*(4), 1058–1072.
- Paas, F. G. W. C. (1992). Training strategies for attaining transfer of problem-solving skill in statistics: A cognitive-load approach. *Journal of Educational Psychology, 84*(4), 429–434.
- Riduwan. (2015). *Skala Pengukuran Variabel-Variabel Penelitian*. Alfabeta.
- Sauro, J. (2011). *A Practical Guide to the System Usability Scale*. Measuring Usability LLC.

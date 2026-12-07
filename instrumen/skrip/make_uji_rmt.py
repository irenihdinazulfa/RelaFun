"""Instrumen uji coba Tahap 3: pembelajaran RMT (S-A) vs RMT + aplikasi RelaFun (S-B).

Tugas dosen: 2 siswa, 2 pertemuan (2 x 40 menit), pengukuran beban kognitif tiap pertemuan,
pretest dan posttest Mathematical Literacy. Keduanya diajar oleh peneliti.

Pemakaian:  python instrumen/skrip/make_uji_rmt.py <folder_html>
Menghasilkan HTML; scripts/... (PowerShell + Microsoft Word) mengubahnya menjadi .docx di instrumen/.
Hanya pustaka standar Python. Tidak ada data pribadi siswa: siswa ditulis dengan kode S-A dan S-B.
"""
from __future__ import annotations

import html
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
E = html.escape

APP = "RelaFun"
LINK = "https://relafun.netlify.app"
JUDUL = ("Pengembangan Aplikasi RelaFun Berbasis Cognitive Load Theory "
         "pada Materi Relasi dan Fungsi Kelas VIII SMP")
PENELITI = "Iren Ihdina Zulfa (NIM 2225250019)"

CSS = """
@page { size: 21cm 29.7cm; margin: 2cm 2cm 2cm 2cm; }
body { font-family: Calibri, Arial, sans-serif; font-size: 11pt; color: #222; }
h1 { font-size: 16pt; color: #D6336C; margin: 0 0 2pt 0; }
h2 { font-size: 12.5pt; color: #D6336C; margin: 14pt 0 5pt 0; border-bottom: 1px solid #F3B6CB; padding-bottom: 2pt; }
h3 { font-size: 11pt; color: #333; margin: 10pt 0 4pt 0; }
p { margin: 0 0 5pt 0; line-height: 120%; }
.sub { color: #555; font-size: 9.5pt; margin-bottom: 2pt; }
.small { font-size: 9.5pt; color: #444; }
li { margin-bottom: 3pt; }
table.g { border-collapse: collapse; width: 100%; margin-bottom: 6pt; }
table.g th { background: #FDE3EC; border: 1px solid #C9C9C9; padding: 4pt 5pt; font-size: 10pt; text-align: left; vertical-align: top; }
table.g td { border: 1px solid #C9C9C9; padding: 4pt 5pt; font-size: 10pt; vertical-align: top; }
td.c, th.c { text-align: center; }
td.box { height: 5.2cm; }
td.boxs { height: 2.6cm; }
.note { background: #FFF6E5; border: 1px solid #F0C27B; padding: 5pt 7pt; }
.pb { page-break-before: always; }
"""


def doc(title: str, body: str) -> str:
    return f'<html><head><meta charset="utf-8"><title>{E(title)}</title><style>{CSS}</style></head><body>{body}</body></html>'


def head(title: str, note: str) -> str:
    return (f"<h1>{E(title)}</h1><p class=sub>{E(JUDUL)}</p>"
            f"<p class=sub>Peneliti: {E(PENELITI)} &middot; {E(note)}</p>")


def table(headers, rows, widths=None, cls="g") -> str:
    cols = "".join(f'<col style="width:{w}">' for w in widths) if widths else ""
    th = "".join(f"<th>{h}</th>" for h in headers) if headers else ""
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class={cls}>{cols}{"<tr>" + th + "</tr>" if th else ""}{trs}</table>'


def ul(items, ordered=False) -> str:
    tag = "ol" if ordered else "ul"
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"


BOX = "&#9744;"   # kotak centang


def write(name: str, title: str, body: str) -> None:
    (OUT / f"{name}.html").write_text(doc(title, body), encoding="utf-8")
    print("ok", name)


# =====================================================================================
# Soal posttest Mathematical Literacy (setara dengan pretest = instrumen 09)
# =====================================================================================
POST = [
    ("Soal 1", "Mathematical Reasoning",
     "Tempat penyewaan sepeda A memasang tarif Rp5.000 per jam tanpa biaya pendaftaran. Tempat penyewaan B memasang "
     "biaya pendaftaran Rp12.000 ditambah Rp3.000 per jam. Dina akan menyewa sepeda selama 4 jam. Di tempat mana Dina "
     "sebaiknya menyewa agar biayanya sesedikit mungkin? Jelaskan alasan matematis Anda menggunakan konsep fungsi."),
    ("Soal 2", "Formulating Situations Mathematically",
     "Sebuah layanan ojek daring menetapkan biaya awal Rp6.000 dan tarif tambahan Rp2.500 untuk setiap kilometer "
     "perjalanan. Sari memiliki uang Rp30.000 dan ingin pergi ke perpustakaan yang jaraknya 9 km dari rumahnya. "
     "Ubahlah situasi tersebut menjadi model matematika fungsi linier untuk menentukan apakah uang Sari cukup, "
     "kemudian selesaikan."),
    ("Soal 3", "Employing Mathematical Concepts, Facts, and Procedures",
     "Persentase baterai sebuah HP dimodelkan dengan fungsi f(x) = −8x + 95, di mana x adalah waktu dalam jam setelah "
     "pukul 13.00 dan f(x) adalah persentase baterai (%). Berapa persen baterai HP tersebut pada pukul 15.30? "
     "Tunjukkan langkah perhitungan Anda."),
    ("Soal 4", "Interpreting, Applying, and Evaluating Mathematical Outcomes",
     "Keuntungan seorang penjual es teh dirumuskan dengan fungsi g(x) = 2.000x − 60.000, dengan x adalah banyak gelas "
     "yang terjual dan g(x) adalah keuntungan dalam rupiah. Seorang siswa menghitung g(20) = 2.000(20) − 60.000 = "
     "−20.000. Siswa tersebut menyimpulkan bahwa rumus itu salah karena keuntungan tidak mungkin bernilai negatif. "
     "Apakah Anda setuju dengan kesimpulan tersebut? Jelaskan makna dari hasil −20.000 dan tentukan berapa minimal "
     "gelas yang harus terjual agar penjual mulai mendapatkan keuntungan (g(x) > 0)."),
]

PRE_SINGKAT = [
    "Provider internet A (Rp2.000/GB) vs B (Rp30.000 + Rp1.000/GB), x = 25 GB",
    "Taksi: Rp8.000 + Rp4.500/km, 10 km, uang Rp50.000",
    "Suhu f(x) = −2x + 30, pukul 15.30 (x = 3,5)",
    "Tas h(x) = 50.000x − 150.000, klaim h(2) = −50.000, minimal tas",
]
POST_SINGKAT = [
    "Sewa sepeda A (Rp5.000/jam) vs B (Rp12.000 + Rp3.000/jam), x = 4 jam",
    "Ojek daring: Rp6.000 + Rp2.500/km, 9 km, uang Rp30.000",
    "Baterai HP f(x) = −8x + 95, pukul 15.30 (x = 2,5)",
    "Es teh g(x) = 2.000x − 60.000, klaim g(20) = −20.000, minimal gelas",
]
KESETARAAN = [
    "Sama: dua fungsi linear (tanpa dan dengan biaya awal), dibandingkan pada satu nilai x yang lebih kecil dari titik "
    "impas; pilihan tanpa biaya awal lebih murah. Titik impas: pretest 30 GB, posttest 6 jam.",
    "Sama: model f(x) = ax + b, satu substitusi, lalu dibandingkan dengan uang yang dimiliki. Berbeda: pretest uang "
    "kurang Rp3.000, posttest uang cukup dan sisa Rp1.500 (siswa tidak bisa menebak dari pola “pasti kurang”).",
    "Sama: fungsi dengan koefisien negatif, x = waktu sejak jam tertentu, konversi 30 menit = 0,5 jam, perkalian "
    "bilangan negatif dengan desimal.",
    "Sama: fungsi keuntungan ax − b, klaim keliru tentang nilai negatif, menafsirkan rugi, menyelesaikan pertidaksamaan, "
    "dan memeriksa bilangan bulat. Pretest: x > 3 → minimal 4; posttest: x > 30 → minimal 31.",
]

KISI_POST = [
    ("Mengidentifikasi hubungan, membandingkan alternatif, memberikan alasan matematis, dan mengambil keputusan.",
     "Disajikan dua tarif sewa sepeda, siswa dapat menyatakan biaya tiap tempat sebagai fungsi linear, membandingkan "
     "nilai fungsi pada x = 4, dan memutuskan tempat yang lebih hemat disertai alasan matematis.", "C4 (menganalisis)"),
    ("Mengidentifikasi informasi relevan, menetapkan besaran/variabel, dan membangun model matematika.",
     "Disajikan situasi tarif ojek daring, siswa dapat menetapkan variabel, menyusun model f(x) = 2.500x + 6.000, "
     "menghitung f(9), dan menentukan apakah uang Rp30.000 cukup.", "C3–C4 (menerapkan–menganalisis)"),
    ("Memilih dan menerapkan konsep, operasi, rumus, atau prosedur secara tepat dan runtut.",
     "Disajikan fungsi baterai f(x) = −8x + 95, siswa dapat mengubah pukul 15.30 menjadi x = 2,5 dan menghitung nilai "
     "fungsi dengan operasi bilangan bulat dan desimal secara runtut.", "C3 (menerapkan)"),
    ("Menafsirkan hasil dalam konteks, memeriksa kewajaran, serta mengevaluasi klaim atau perhitungan.",
     "Disajikan klaim siswa tentang nilai g(20) negatif, siswa dapat mengevaluasi klaim, menafsirkan −20.000 sebagai "
     "kerugian, dan menentukan banyak gelas minimal agar g(x) > 0 beserta pemeriksaan kewajarannya.", "C5 (mengevaluasi)"),
]

# (langkah, jawaban yang diharapkan, kriteria skor, skor maksimal) — struktur sama dengan pretest (instrumen 10)
RUBRIK_POST = [
    [("1. Mengidentifikasi hubungan", "x = lama sewa (jam); A(x) = 5.000x; B(x) = 12.000 + 3.000x",
      "3: variabel didefinisikan dan kedua fungsi umum benar<br>2: kedua fungsi benar, tetapi variabel tidak didefinisikan "
      "atau notasi kurang tepat<br>1: hubungan benar hanya untuk x = 4 (tanpa rumus umum)<br>0: tidak ada / salah", 3),
     ("2. Membandingkan alternatif", "A(4) = 5.000 × 4 = 20.000; B(4) = 12.000 + 3.000 × 4 = 24.000; 20.000 &lt; 24.000",
      "1: A(4) benar<br>1: B(4) benar<br>1: kedua nilai dibandingkan (termasuk selisih Rp4.000)", 3),
     ("3. Alasan matematis (konsep fungsi)",
      "Pada x = 4, nilai fungsi A lebih kecil dari B dengan selisih Rp4.000. Nilai tambah: titik impas A(x) = B(x) di x = 6 jam",
      "2: alasan memakai perbandingan nilai fungsi beserta ukurannya (selisih atau titik impas)<br>1: alasan hanya menyebut "
      "hasil yang lebih kecil<br>0: tanpa alasan", 2),
     ("4. Mengambil keputusan", "Dina sebaiknya menyewa di tempat A",
      "2: keputusan tepat dan ditulis dalam kalimat kesimpulan sesuai konteks<br>1: keputusan tepat tanpa kalimat "
      "kesimpulan<br>0: keputusan salah", 2)],
    [("1. Mengidentifikasi informasi relevan", "Biaya awal Rp6.000; tarif Rp2.500/km; jarak 9 km; uang Sari Rp30.000",
      "2: semua informasi relevan ditulis<br>1: sebagian<br>0: tidak ada", 2),
     ("2. Menetapkan besaran/variabel", "x = jarak perjalanan (km); f(x) = ongkos ojek (rupiah)",
      "2: x dan f(x) jelas artinya (tertulis atau jelas dari konteks)<br>1: hanya salah satu yang jelas<br>0: tidak ada", 2),
     ("3. Membangun model matematika", "f(x) = 2.500x + 6.000",
      "2: model benar<br>1: model kurang tepat (a dan b tertukar, atau konstanta hilang)<br>0: tidak ada / salah", 2),
     ("4. Menyelesaikan model", "f(9) = 2.500 × 9 + 6.000 = 22.500 + 6.000 = 28.500",
      "1: substitusi x = 9 benar<br>1: hasil Rp28.500 benar", 2),
     ("5. Alasan / kesimpulan", "28.500 &lt; 30.000, jadi uang Sari cukup; sisa Rp1.500",
      "2: kesimpulan tepat dengan perbandingan dan selisih<br>1: kesimpulan tepat tanpa alasan<br>0: salah", 2)],
    [("1. Memilih konsep: menentukan nilai x",
      "Pukul 15.30 adalah 2 jam 30 menit setelah 13.00; 30 menit = 0,5 jam, jadi x = 2,5",
      "3: x = 2,5 disertai penjelasan<br>2: x = 2,5 tanpa penjelasan<br>1: selisih waktu benar, tetapi konversi salah "
      "(mis. x = 2,3)<br>0: salah (mis. x = 15,5)", 3),
     ("2. Menerapkan rumus (substitusi)", "f(2,5) = −8(2,5) + 95",
      "2: substitusi benar dengan penulisan yang tepat<br>1: substitusi benar, penulisan kurang tepat<br>0: salah", 2),
     ("3. Operasi hitung runtut", "−8 × 2,5 = −20; −20 + 95 = 75",
      "1: perkalian dengan tanda negatif benar<br>1: penjumlahan benar<br>1: hasil 75 benar", 3),
     ("4. Kesimpulan", "Baterai HP pada pukul 15.30 adalah 75%",
      "2: kesimpulan lengkap dengan satuan %<br>1: hasil benar tanpa satuan/kalimat<br>0: tidak ada", 2)],
    [("1. Mengevaluasi klaim", "Tidak setuju: perhitungan g(20) benar dan rumusnya tidak salah",
      "2: tidak setuju disertai alasan<br>1: tidak setuju tanpa alasan<br>0: setuju", 2),
     ("2. Menafsirkan hasil dalam konteks", "−20.000 berarti penjual rugi Rp20.000 (modal Rp60.000 belum tertutup)",
      "2: makna rugi dan besarnya disebutkan<br>1: hanya menyebut “rugi”<br>0: salah", 2),
     ("3. Menyelesaikan g(x) &gt; 0", "2.000x − 60.000 &gt; 0 → 2.000x &gt; 60.000 → x &gt; 30",
      "1: pertidaksamaan ditulis<br>1: langkah penyelesaian benar<br>1: x &gt; 30", 3),
     ("4. Memeriksa kewajaran", "x adalah banyak gelas (bilangan cacah); g(30) = 0 (impas), g(31) = 2.000 &gt; 0",
      "1: ada pemeriksaan batas atau alasan bilangan bulat<br>0: tidak ada", 1),
     ("5. Kesimpulan", "Penjual mulai untung jika menjual minimal 31 gelas",
      "2: minimal 31 gelas dalam kalimat kesimpulan<br>1: jawaban benar tanpa kalimat<br>0: salah (mis. 30 gelas)", 2)],
]
assert all(sum(r[3] for r in rub) == 10 for rub in RUBRIK_POST)

# Pemeriksaan hitungan kunci (agar kunci pasti benar)
assert 5000 * 4 == 20000 and 12000 + 3000 * 4 == 24000 and 12000 / (5000 - 3000) == 6
assert 2500 * 9 + 6000 == 28500 and 30000 - 28500 == 1500
assert -8 * 2.5 + 95 == 75
assert 2000 * 20 - 60000 == -20000 and 60000 / 2000 == 30 and 2000 * 30 - 60000 == 0 and 2000 * 31 - 60000 == 2000


# =====================================================================================
# 12 Protokol uji coba
# =====================================================================================
def protokol() -> str:
    b = head("Protokol Uji Coba: Pembelajaran RMT dan RMT + Aplikasi RelaFun",
             "2 siswa · 2 pertemuan × 40 menit · pretest & posttest Mathematical Literacy")
    b += "<h2>A. Tujuan</h2>"
    b += ("<p>Membandingkan <b>hasil Mathematical Literacy</b> (pretest–posttest) dan <b>beban kognitif</b> tiap "
          "pertemuan pada dua siswa yang diajar oleh peneliti yang sama: siswa S-A dengan pendekatan <b>Rigorous "
          "Mathematical Thinking (RMT)</b>, dan siswa S-B dengan pendekatan <b>RMT + aplikasi RelaFun</b>.</p>")
    b += "<h2>B. Desain</h2>"
    b += table(["Siswa", "Perlakuan", "Pengajar", "Media belajar"], [
        ["<b>S-A</b>", "RMT", "Peneliti", "Papan tulis/kertas, lembar kerja RMT (lampiran instrumen 13), 4 soal latihan"],
        ["<b>S-B</b>", "RMT + aplikasi", "Peneliti",
         f"Sama dengan S-A, ditambah aplikasi {APP} ({LINK}): modul materi dan Asisten Belajar"],
    ], ["10%", "17%", "13%", "60%"])
    b += ("<p class=note><b>Agar perbandingan adil, yang SAMA untuk kedua siswa:</b> pengajar, materi, 4 soal latihan, "
          "urutan 6 tahap RMT, pertanyaan mediasi, durasi, waktu belajar (usahakan jam yang sama), soal pretest/posttest, "
          "dan angket beban kognitif. <b>Yang BERBEDA hanya satu:</b> S-B memakai aplikasi RelaFun.</p>")
    b += "<h2>C. Kriteria dan kode siswa</h2>"
    b += ul(["Siswa SMP kelas VIII (materi Relasi dan Fungsi sudah atau sedang dipelajari di sekolah).",
             "Belum pernah mengerjakan soal Mathematical Literacy instrumen 09 (bukan S01, narasumber wawancara).",
             "Kemampuan matematika awal kira-kira setara (mis. nilai rapor atau saran guru); pembagian S-A/S-B diundi.",
             "Orang tua/wali menandatangani surat persetujuan (bagian H) dan siswa bersedia.",
             "Di semua dokumen dan aplikasi siswa ditulis dengan kode <b>S-A</b> / <b>S-B</b> dan nama panggilan. "
             "Nama asli hanya ada di surat persetujuan (kertas, tidak diunggah ke GitHub/Drive publik)."])
    b += "<h2>D. Jadwal untuk setiap siswa</h2>"
    b += table(["Urutan", "Kegiatan", "Instrumen", "Waktu"], [
        ["1", "<b>Pretest</b> Mathematical Literacy (sebelum pembelajaran)", "09 Soal ML (pretest)", "40 menit"],
        ["2", "<b>Pertemuan 1</b>: membuat model fungsi dan menghitung nilainya (Soal latihan 2 dan 3)",
         "13 Rencana pembelajaran (P1); lembar observasi G", "35 menit"],
        ["3", "Pengukuran beban kognitif pertemuan 1", "16 Angket beban kognitif", "5 menit"],
        ["4", "<b>Pertemuan 2</b> (1–3 hari setelah P1): membandingkan dan menafsirkan (Soal latihan 1 dan 4)",
         "13 Rencana pembelajaran (P2); lembar observasi G", "35 menit"],
        ["5", "Pengukuran beban kognitif pertemuan 2", "16 Angket beban kognitif", "5 menit"],
        ["6", "<b>Posttest</b> Mathematical Literacy (soal setara, berbeda dari pretest)", "14 Soal ML (posttest)",
         "40 menit"],
    ], ["10%", "52%", "26%", "12%"])
    b += ("<p class=small>Pretest boleh pada hari yang sama sebelum Pertemuan 1 (beri istirahat 10 menit). Posttest boleh "
          "setelah Pertemuan 2 (istirahat 10 menit) atau keesokan harinya. Pakai pola yang sama untuk S-A dan S-B.</p>")
    b += "<h2>E. Persiapan</h2>"
    b += ul([f"{BOX} Cetak: 09 pretest (2), 14 posttest (2), 16 angket (4: S-A P1, S-A P2, S-B P1, S-B P2), "
             "lembar kerja RMT dari instrumen 13 (4 lembar untuk S-A; 4 lembar coretan untuk S-B), lembar observasi G (4).",
             f"{BOX} S-B: HP/laptop dengan internet; buka {LINK}; daftar akun siswa memakai kode kelas guru dan nama "
             "panggilan; coba masuk ke menu <b>Asisten</b> sebelum hari-H.",
             f"{BOX} Stopwatch/jam, alat tulis, kertas buram. Perekam suara hanya bila diizinkan orang tua.",
             f"{BOX} Kunci jawaban (10 dan 15) disimpan peneliti; jangan diperlihatkan kepada siswa."])
    b += "<h2>F. Aturan saat pretest dan posttest</h2>"
    b += ul(["Dikerjakan sendiri, 40 menit, tanpa kalkulator, HP, atau aplikasi (termasuk S-B).",
             "Peneliti tidak memberi petunjuk; hanya menjawab pertanyaan tentang maksud kata dalam soal.",
             "Catat jam mulai dan selesai. Nilai dengan pedoman penskoran bertahap (10: pretest, 15: posttest).",
             "Masukkan skor tiap soal ke file 17 (sel kuning)."])
    b += "<h2 class=pb>G. Lembar observasi pertemuan</h2>"
    b += table(None, [["Kode siswa: S-A / S-B", "Pertemuan ke: 1 / 2", "Tanggal:", "Jam mulai–selesai:"]],
               ["25%", "25%", "20%", "30%"])
    b += table(["Tahap RMT", "Terlaksana", "Fungsi kognitif yang terlihat / ucapan siswa", "Petunjuk (tingkat 1–3)"],
               [[f"{i}. {n}", f"{BOX} ya<br>{BOX} tidak", "", ""] for i, n in enumerate(
                   ["Orientasi", "Mendefinisikan masalah", "Merencanakan & memilih alat", "Membangun model",
                    "Mengolah & memeriksa", "Bukti logis & refleksi"], 1)],
               ["24%", "16%", "42%", "18%"])
    b += ("<table class=g>" + "".join(
        f'<tr><td style="height:3cm">{t}</td></tr>' for t in
        ["Kesulitan yang muncul:", "Khusus S-B — fitur aplikasi yang dipakai dan kendala teknis:",
         "Catatan lain (sikap, waktu, kelelahan):"]) + "</table>")
    b += "<h2 class=pb>H. Surat persetujuan orang tua/wali</h2>"
    b += "<p>Kepada Yth. Bapak/Ibu orang tua/wali siswa,</p>"
    b += (f"<p>Saya, {E(PENELITI)}, mahasiswa yang sedang mengembangkan aplikasi belajar matematika {APP} untuk materi "
          "Relasi dan Fungsi kelas VIII. Dengan hormat, saya memohon izin agar putra/putri Bapak/Ibu dapat ikut serta "
          "dalam uji coba pembelajaran.</p>")
    b += ul(["Kegiatan: (1) mengerjakan soal sebelum belajar (40 menit), (2) belajar bersama peneliti selama dua "
             "pertemuan @ 40 menit, (3) mengisi angket singkat di akhir setiap pertemuan, dan (4) mengerjakan soal setelah "
             "belajar (40 menit). Sebagian siswa belajar memakai aplikasi di HP/laptop.",
             "Hasil kegiatan tidak memengaruhi nilai rapor.",
             "Identitas anak dirahasiakan: data hanya ditulis dengan kode (S-A/S-B). Tidak ada foto wajah yang dipublikasikan.",
             "Anak boleh berhenti kapan saja tanpa konsekuensi apa pun."])
    b += f"<p>{BOX} MENGIZINKAN anak saya ikut serta &nbsp;&nbsp;&nbsp; {BOX} TIDAK MENGIZINKAN</p>"
    b += table(None, [["Nama anak:", "Nama orang tua/wali:"], ["Tanggal:", "Tanda tangan:<br><br><br>"]], ["50%", "50%"])
    b += (f"<p>Persetujuan siswa: {BOX} Saya bersedia ikut belajar dan mengerjakan soal. &nbsp; Tanda tangan siswa: "
          "……………………</p>")
    return b


# =====================================================================================
# 13 Rencana pembelajaran RMT
# =====================================================================================
TAHAP = [("Orientasi", "Apa saja yang diketahui? Beri label tiap angka (satuannya apa?)."),
         ("Mendefinisikan masalah", "Apa yang ditanyakan? Tulis dengan kalimatmu sendiri."),
         ("Merencanakan & memilih alat", "Alat apa yang cocok: tabel, garis waktu, atau rumus fungsi? Mengapa?"),
         ("Membangun model", "Apa yang berubah (x)? Apa yang tetap? Tulis f(x) = …"),
         ("Mengolah & memeriksa", "Hitung langkah demi langkah. Apakah hasilnya masuk akal?"),
         ("Bukti logis & refleksi", "Apa buktimu? Fungsi kognitif apa yang kamu pakai? Di mana lagi cara ini berguna?")]


def rpp_tabel(rows) -> str:
    return table(["Menit", "Tahap / kegiatan (sama untuk S-A dan S-B)", "S-A: RMT", "S-B: RMT + RelaFun"], rows,
                 ["9%", "41%", "23%", "27%"])


def rencana() -> str:
    b = head("Rencana Pembelajaran RMT — 2 Pertemuan", "S-A: RMT · S-B: RMT + aplikasi RelaFun · 2 × 40 menit")
    b += "<h2>A. Identitas</h2>"
    b += table(None, [
        ["Materi", "Relasi dan Fungsi: fungsi linear dalam masalah sehari-hari (Mathematical Literacy)"],
        ["Kelas / alokasi", "VIII SMP / 2 pertemuan × 40 menit (35 menit belajar + 5 menit angket beban kognitif)"],
        ["Pendekatan", "Rigorous Mathematical Thinking (Kinard &amp; Kozulin, 2008): guru sebagai mediator (MLE)"],
        ["Tujuan", "Siswa dapat (1) membuat model fungsi linear dari cerita, (2) menghitung nilai fungsi dengan teliti, "
                   "(3) membandingkan dua pilihan dengan nilai fungsi, dan (4) menafsirkan hasil serta memeriksa "
                   "kewajarannya."],
        ["Soal latihan", "4 soal Mathematical Literacy yang sama dengan pretest (instrumen 09). Untuk S-B soal ini ada "
                         "di menu <b>Asisten</b>. Posttest memakai soal setara yang berbeda (instrumen 14)."],
    ], ["22%", "78%"])
    b += "<h2>B. Prinsip mediasi (berlaku untuk kedua siswa)</h2>"
    b += ul(["<b>Intensionalitas</b>: sebelum tiap langkah, sebut tujuannya (“Sekarang kita kumpulkan dulu informasinya”).",
             "<b>Makna</b>: jelaskan mengapa langkah itu penting. <b>Transendensi</b>: kaitkan dengan situasi lain.",
             "<b>Rasa mampu</b>: puji bagian yang benar secara spesifik.",
             "<b>Tidak memberi jawaban akhir.</b> Satu langkah per giliran. Bila siswa macet, beri petunjuk bertingkat: "
             "tingkat 1 pertanyaan pemandu → tingkat 2 alat berpikir (tabel, garis waktu) → tingkat 3 contoh serupa dengan "
             "angka berbeda. Catat tingkat petunjuk di lembar observasi.",
             "Selalu tanyakan: “Apa buktimu?” dan “Fungsi kognitif apa yang kamu pakai?”"])
    b += table(["Tahap RMT", "Pertanyaan mediasi baku (dipakai untuk S-A dan S-B)"],
               [[f"{i}. {n}", q] for i, (n, q) in enumerate(TAHAP, 1)], ["30%", "70%"])
    b += "<h2>C. Pertemuan 1 — Membuat model dan menghitung nilai fungsi</h2>"
    b += ("<p>Fokus: <i>Formulating</i> dan <i>Employing</i>. Soal latihan: <b>Soal 2</b> (ongkos taksi) dan "
          "<b>Soal 3</b> (suhu kota).</p>")
    b += rpp_tabel([
        ["0–4", "<b>Pembuka.</b> Sapa, jelaskan tujuan hari ini, tanya pengalaman naik taksi/ojek (makna).",
         "Lisan", "Buka RelaFun, masuk akun, buka menu <b>Asisten</b>"],
        ["4–19", "<b>Soal 2 lewat 6 tahap RMT.</b> Orientasi (tarif buka pintu, tarif per km, jarak, uang) → masalah "
                 "(cukupkah uangnya?) → alat (tabel jarak–ongkos atau rumus) → model f(x) = 4.500x + 8.000 → olah f(10) "
                 "→ bukti (bandingkan dengan Rp50.000).",
         "Lembar kerja RMT Soal 2; tabel di kertas", "Asisten → <b>Soal 2 · Ongkos taksi</b>; siswa mengetik tiap "
                                                     "langkah, peneliti memediasi lisan"],
        ["19–31", "<b>Soal 3 lewat 6 tahap RMT.</b> Fokus konversi 15.30 → x = 3,5 dan aturan tanda −2 × 3,5.",
         "Lembar kerja RMT Soal 3; garis waktu 12.00–16.00", "Modul <b>Operasi Bilangan Bulat &amp; Desimal</b> "
                                                             "(bagian desimal waktu, ±2 menit) → Asisten <b>Soal 3 · Suhu kota</b>"],
        ["31–35", "<b>Refleksi.</b> Fungsi kognitif apa yang dipakai hari ini? Di mana lagi rumus seperti ini dipakai?",
         "Lisan, tulis 1 kalimat", "Layar ringkasan fungsi kognitif di Asisten + lisan"],
        ["35–40", "<b>Angket beban kognitif</b> (instrumen 16, pertemuan 1).", "Kertas", "Kertas (bukan di aplikasi)"],
    ])
    b += "<h2>D. Pertemuan 2 — Membandingkan dan menafsirkan hasil</h2>"
    b += ("<p>Fokus: <i>Reasoning</i> dan <i>Interpreting</i>. Soal latihan: <b>Soal 1</b> (paket internet) dan "
          "<b>Soal 4</b> (keuntungan pedagang tas).</p>")
    b += rpp_tabel([
        ["0–3", "<b>Pembuka.</b> Ulas singkat model f(x) = ax + b dari pertemuan 1; tujuan hari ini.", "Lisan",
         "Masuk akun, buka <b>Asisten</b>"],
        ["3–18", "<b>Soal 1 lewat 6 tahap RMT.</b> Dua fungsi A(x) = 2.000x dan B(x) = 30.000 + 1.000x, hitung A(25) dan "
                 "B(25), alasan dengan selisih (nilai tambah: titik impas 30 GB), keputusan.",
         "Lembar kerja RMT Soal 1; tabel dua kolom", "Modul <b>Membandingkan Dua Pilihan</b> (±2 menit) → Asisten "
                                                     "<b>Soal 1 · Paket internet</b>"],
        ["18–31", "<b>Soal 4 lewat 6 tahap RMT.</b> Evaluasi klaim, makna −50.000 (rugi), pertidaksamaan h(x) &gt; 0, "
                  "periksa h(3) dan h(4), kesimpulan minimal 4 tas.",
         "Lembar kerja RMT Soal 4", "Modul <b>Menghitung dan Menafsirkan Hasil</b> (±2 menit) → Asisten <b>Soal 4 · "
                                    "Keuntungan pedagang tas</b>"],
        ["31–35", "<b>Refleksi akhir.</b> Bandingkan cara berpikir di 4 soal; apa yang berubah dari pertemuan 1?",
         "Lisan, tulis 1 kalimat", "Ringkasan di Asisten + lisan; isi skala usaha 1–5 di aplikasi"],
        ["35–40", "<b>Angket beban kognitif</b> (instrumen 16, pertemuan 2).", "Kertas", "Kertas (bukan di aplikasi)"],
    ])
    b += ("<p class=note>Catatan keadilan: bila S-B selesai lebih cepat karena aplikasi, gunakan sisa waktu untuk "
          "refleksi lisan (bukan soal tambahan). Bila S-A memerlukan petunjuk tingkat 3, beri contoh serupa dengan angka "
          "berbeda — sama seperti petunjuk tingkat 3 di aplikasi.</p>")
    b += "<h2 class=pb>E. Lampiran — Lembar kerja RMT (cetak 1 lembar per soal)</h2>"
    b += table(None, [["Kode siswa: S-A / S-B", "Pertemuan: 1 / 2", "Soal latihan nomor: ……"]], ["34%", "33%", "33%"])
    b += ("<table class=g><tr><th style='width:34%'>Tahap</th><th style='width:66%'>Tulis di sini</th></tr>"
          + "".join(f"<tr><td style='width:34%'><b>{i}. {E(n)}</b><br><span class=small>{E(q)}</span></td>"
                    f"<td class=boxs style='width:66%'></td></tr>"
                    for i, (n, q) in enumerate(TAHAP, 1)) + "</table>")
    return b


# =====================================================================================
# 14 Soal posttest ML
# =====================================================================================
def posttest() -> str:
    b = head("Soal Posttest Mathematical Literacy", "Materi Relasi dan Fungsi (Kelas VIII SMP) · 40 menit")
    b += table(None, [["Kode siswa: S-A / S-B", "Tanggal:", "Jam mulai–selesai:"]], ["40%", "25%", "35%"])
    b += "<h2>Petunjuk</h2>"
    b += ul(["Kerjakan sendiri. Tidak boleh memakai kalkulator, HP, atau aplikasi.",
             "Untuk setiap soal tuliskan: (1) apa yang diketahui, (2) model atau rumus yang dipakai, (3) langkah "
             "perhitungan, dan (4) kesimpulan dengan kalimatmu sendiri.",
             "Waktu 40 menit. Kerjakan soal yang paling mudah dulu."], ordered=True)
    # Satu soal per halaman, agar soal tidak terpisah dari kotak jawabannya dan ruang menulis cukup.
    tinggi = ["10cm", "16cm", "16cm", "14cm"]
    for i, (no, kemampuan, teks) in enumerate(POST):
        pb = " class=pb" if i > 0 else ""
        b += f"<h3{pb}>{no}</h3><p>{E(teks)}</p>"
        b += (f'<table class=g><tr><td style="height:{tinggi[i]}"><span class=small>Jawaban:</span></td></tr>'
              "</table>")
    return b


# =====================================================================================
# 15 Kisi-kisi, kunci, penskoran posttest
# =====================================================================================
def kisi_post() -> str:
    b = head("Kisi-kisi, Kunci, dan Penskoran Posttest Mathematical Literacy",
             "Untuk peneliti · setara dengan pretest (instrumen 09 dan 10)")
    b += "<h2>A. Kesetaraan pretest dan posttest</h2>"
    b += ("<p>Posttest memakai indikator, level kognitif, struktur langkah, dan skor yang sama dengan pretest; hanya "
          "konteks dan angkanya berbeda. Dengan begitu kenaikan nilai tidak berasal dari siswa yang hafal soal.</p>")
    b += table(["No", "Pretest (09)", "Posttest (14)", "Kesetaraan"],
               [[str(i + 1), E(PRE_SINGKAT[i]), E(POST_SINGKAT[i]), E(KESETARAAN[i])] for i in range(4)],
               ["5%", "27%", "27%", "41%"])
    b += "<h2>B. Kisi-kisi posttest</h2>"
    b += table(["No", "Indikator kompetensi (PISA)", "Indikator soal", "Level"],
               [[str(i + 1), E(k), E(s), E(l)] for i, (k, s, l) in enumerate(KISI_POST)], ["5%", "30%", "50%", "15%"])
    b += "<h2 class=pb>C. Kunci jawaban dan penskoran bertahap</h2>"
    b += "<p>Setiap soal bernilai 10; total 40. Cara lain yang benar dan runtut diberi skor penuh. Skor berantai: bila " \
         "langkah awal salah tetapi langkah berikutnya benar terhadap hasil sebelumnya, langkah berikutnya tetap diberi skor.</p>"
    for (no, kemampuan, _), rub in zip(POST, RUBRIK_POST):
        b += f"<h3>{no} — {E(kemampuan)}</h3>"
        b += table(["Langkah", "Jawaban yang diharapkan", "Kriteria skor", "Maks"],
                   [[E(l), j, k, f"<b>{m}</b>"] for l, j, k, m in rub] + [["", "", "<b>Jumlah</b>", "<b>10</b>"]],
                   ["20%", "34%", "38%", "8%"])
    b += "<h2>D. Pengolahan nilai</h2>"
    b += table(["Rumus", "Kategori"], [
        ["Nilai = skor ÷ 40 × 100", "≥ 85 sangat baik; ≥ 70 baik; ≥ 55 cukup; &lt; 55 perlu bimbingan (sama dengan instrumen 10)"],
        ["N-gain = (posttest − pretest) ÷ (100 − pretest)", "≥ 0,7 tinggi; ≥ 0,3 sedang; &lt; 0,3 rendah (Hake, 1999)"],
    ], ["45%", "55%"])
    b += "<p class=small>Semua kunci dihitung ulang dengan skrip pembuat dokumen ini (assert) sebelum dicetak.</p>"
    return b


# =====================================================================================
# 16 Angket beban kognitif per pertemuan (netral: berlaku untuk S-A dan S-B)
# =====================================================================================
ITEMS_CL = [
    "Materi yang dipelajari hari ini sangat rumit.",
    "Rumus-rumus (misalnya f(x) = ax + b) yang dipelajari hari ini sangat rumit.",
    "Konsep dan istilah (fungsi, variabel, nilai fungsi) yang dipelajari hari ini sangat rumit.",
    "Penjelasan dan petunjuk dalam pembelajaran hari ini sangat tidak jelas.",
    "Penjelasan dan petunjuk dalam pembelajaran hari ini tidak membantu saya belajar.",
    "Penjelasan dalam pembelajaran hari ini memakai bahasa yang sulit dimengerti.",
    "Pembelajaran hari ini benar-benar membuat saya lebih paham materi fungsi.",
    "Pembelajaran hari ini membuat saya lebih paham cara membuat model fungsi dan menghitung nilainya.",
    "Pembelajaran hari ini membuat saya lebih paham cara membandingkan dan menafsirkan hasil perhitungan.",
    "Pembelajaran hari ini menambah pengetahuan dan pemahaman saya tentang matematika.",
]


def angket() -> str:
    b = head("Angket Beban Kognitif per Pertemuan", "Diisi siswa di akhir setiap pertemuan (± 5 menit)")
    b += table(None, [["Kode siswa: S-A / S-B", "Pertemuan ke: 1 / 2", "Tanggal:"]], ["40%", "30%", "30%"])
    b += "<h2>Petunjuk</h2>"
    b += ul(["Tidak ada jawaban benar atau salah. Jawablah sesuai yang kamu rasakan.",
             "Jawabanmu tidak memengaruhi nilai rapor.",
             "Lingkari atau beri tanda centang (✓) pada angka yang paling sesuai."], ordered=True)
    b += "<h2>Bagian A. Usaha berpikir</h2>"
    b += "<p>Seberapa besar usaha berpikir yang kamu keluarkan untuk memahami pelajaran hari ini?</p>"
    labels = ["Sangat sangat ringan", "Sangat ringan", "Ringan", "Agak ringan", "Sedang", "Agak berat", "Berat",
              "Sangat berat", "Sangat sangat berat"]
    b += ("<table class=g><tr>" + "".join(f"<th class=c>{i}</th>" for i in range(1, 10)) + "</tr><tr>"
          + "".join(f"<td class=c><span class=small>{E(x)}</span></td>" for x in labels) + "</tr></table>")
    b += "<h2>Bagian B. Pengalaman belajar hari ini</h2>"
    b += "<p>0 = sama sekali tidak setuju, 10 = sangat setuju.</p>"
    b += ("<table class=g><col style='width:5%'><col style='width:51%'>" + "".join("<col style='width:4.4%'>" for _ in range(11))
          + "<tr><th class=c>No</th><th>Pernyataan</th>" + "".join(f"<th class=c>{k}</th>" for k in range(11)) + "</tr>"
          + "".join(f"<tr><td class=c>{i}</td><td>{E(t)}</td>" + "<td></td>" * 11 + "</tr>"
                    for i, t in enumerate(ITEMS_CL, 1)) + "</table>")
    b += "<h2>Bagian C. Pertanyaan terbuka</h2>"
    for i, q in enumerate(["Bagian mana yang paling sulit kamu pahami hari ini? Mengapa?",
                           "Apa yang paling membantu kamu memahami pelajaran hari ini?"], 1):
        b += f'<p>{i}. {q}</p><table class=g><tr><td style="height:3.2cm"></td></tr></table>'
    b += "<h2 class=pb>Lampiran: kisi-kisi dan penskoran (untuk peneliti)</h2>"
    b += table(["Komponen", "Butir", "Makna skor"], [
        ["Usaha mental (Paas, 1992)", "Bagian A", "1–9; makin kecil makin ringan"],
        ["Beban intrinsik (IL)", "B1–B3", "rata-rata 0–10; kerumitan materi itu sendiri (diharapkan setara pada S-A dan S-B)"],
        ["Beban ekstrinsik (EL)", "B4–B6", "rata-rata 0–10; diharapkan RENDAH (cara penyajian tidak membebani)"],
        ["Beban germane (GL)", "B7–B10", "rata-rata 0–10; diharapkan TINGGI (aktivitas membangun pemahaman)"],
    ], ["30%", "15%", "55%"])
    b += ("<p>Angket ini diadaptasi dari angket 03 (Paas, 1992; Leppink dkk., 2013). Perbedaannya: kata “aplikasi” "
          "diganti “pembelajaran hari ini”, supaya <b>butir yang sama</b> bisa diisi siswa S-A (tanpa aplikasi) dan S-B "
          "(dengan aplikasi). Dengan begitu beban kognitif kedua siswa dapat dibandingkan secara adil. Angket diisi "
          "<b>4 kali</b>: S-A P1, S-A P2, S-B P1, S-B P2. Bila ingin menilai kepraktisan aplikasi, S-B boleh mengisi "
          "angket 04 (SUS) sekali setelah posttest.</p>")
    b += "<p class=small>Rujukan: Paas, F. G. W. C. (1992). <i>Journal of Educational Psychology, 84</i>(4), 429–434. " \
         "Leppink, J., dkk. (2013). <i>Behavior Research Methods, 45</i>(4), 1058–1072.</p>"
    return b


write("12_Protokol_Uji_Coba_RMT_dan_RMT_Aplikasi", "Protokol Uji Coba RMT dan RMT + Aplikasi", protokol())
write("13_Rencana_Pembelajaran_RMT_2_Pertemuan", "Rencana Pembelajaran RMT 2 Pertemuan", rencana())
write("14_Soal_Posttest_Mathematical_Literacy", "Soal Posttest Mathematical Literacy", posttest())
write("15_Kisi_Kunci_Penskoran_Posttest_ML", "Kisi-kisi Kunci Penskoran Posttest ML", kisi_post())
write("16_Angket_Beban_Kognitif_Per_Pertemuan", "Angket Beban Kognitif per Pertemuan", angket())

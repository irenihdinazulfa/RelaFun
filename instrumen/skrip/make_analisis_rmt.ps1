# Membuat 17_Analisis_RMT_dan_RMT_Aplikasi.xlsx dengan Microsoft Excel (rumus otomatis).
# Pemakaian: powershell -ExecutionPolicy Bypass -File instrumen\skrip\make_analisis_rmt.ps1 <path_xlsx>
param([string]$Out)
$xl = New-Object -ComObject Excel.Application
$xl.Visible = $false
$xl.DisplayAlerts = $false
function BGR([string]$hex) { $r = [Convert]::ToInt32($hex.Substring(0,2),16); $g = [Convert]::ToInt32($hex.Substring(2,2),16); $b = [Convert]::ToInt32($hex.Substring(4,2),16); return $r + 256*$g + 65536*$b }
$PINK = BGR "FDE3EC"; $YELLOW = BGR "FFF2CC"; $GREY = BGR "F2F2F2"; $TITLE = BGR "D6336C"
try {
  $wb = $xl.Workbooks.Add()
  while ($wb.Worksheets.Count -gt 1) { $wb.Worksheets.Item($wb.Worksheets.Count).Delete() }
  $ws = $wb.Worksheets.Item(1)
  $ws.Name = "Analisis"
  $ws.Cells.Font.Name = "Calibri"; $ws.Cells.Font.Size = 11

  function Head($row, $cols) { for ($i = 0; $i -lt $cols.Count; $i++) { $c = $ws.Cells.Item($row, $i + 1); $c.Value2 = $cols[$i]; $c.Font.Bold = $true; $c.Interior.Color = $PINK; $c.WrapText = $true } }
  function Section($row, $text) { $c = $ws.Cells.Item($row, 1); $c.Value2 = $text; $c.Font.Bold = $true; $c.Font.Size = 12; $c.Font.Color = $TITLE }

  $ws.Cells.Item(1,1).Value2 = "Analisis Uji Coba: RMT (S-A) dan RMT + Aplikasi RelaFun (S-B)"
  $ws.Cells.Item(1,1).Font.Bold = $true; $ws.Cells.Item(1,1).Font.Size = 14; $ws.Cells.Item(1,1).Font.Color = $TITLE
  $ws.Cells.Item(2,1).Value2 = "Isi sel KUNING saja. Sel lain terhitung otomatis. Skor ML tiap soal 0-10 (pedoman 10 dan 15); angket beban kognitif dari instrumen 16."

  # ---------------- A. Mathematical Literacy (baris 4-8)
  Section 4 "A. Mathematical Literacy (skor tiap soal 0-10; nilai = total / 40 x 100)"
  Head 5 @("Kode","Perlakuan","Pre S1","Pre S2","Pre S3","Pre S4","Pre total","Nilai pre","Post S1","Post S2","Post S3","Post S4","Post total","Nilai post","N-gain","Kategori N-gain","Kategori nilai pre","Kategori nilai post")
  $rows = @(@(6,"S-A","RMT"), @(7,"S-B","RMT + aplikasi"))
  foreach ($r in $rows) {
    $n = $r[0]
    $ws.Cells.Item($n,1).Value2 = $r[1]; $ws.Cells.Item($n,2).Value2 = $r[2]
    $ws.Range("C${n}:F${n}").Interior.Color = $YELLOW
    $ws.Range("I${n}:L${n}").Interior.Color = $YELLOW
    $ws.Cells.Item($n,7).Formula = "=IF(COUNT(C${n}:F${n})=4,SUM(C${n}:F${n}),`"`")"
    $ws.Cells.Item($n,8).Formula = "=IF(G${n}=`"`",`"`",G${n}/40*100)"
    $ws.Cells.Item($n,13).Formula = "=IF(COUNT(I${n}:L${n})=4,SUM(I${n}:L${n}),`"`")"
    $ws.Cells.Item($n,14).Formula = "=IF(M${n}=`"`",`"`",M${n}/40*100)"
    $ws.Cells.Item($n,15).Formula = "=IF(OR(H${n}=`"`",N${n}=`"`"),`"`",IF(H${n}=100,`"`",(N${n}-H${n})/(100-H${n})))"
    $ws.Cells.Item($n,16).Formula = "=IF(O${n}=`"`",`"`",IF(O${n}>=0.7,`"Tinggi`",IF(O${n}>=0.3,`"Sedang`",IF(O${n}>=0,`"Rendah`",`"Turun`"))))"
    $ws.Cells.Item($n,17).Formula = "=IF(H${n}=`"`",`"`",IF(H${n}>=85,`"Sangat baik`",IF(H${n}>=70,`"Baik`",IF(H${n}>=55,`"Cukup`",`"Perlu bimbingan`"))))"
    $ws.Cells.Item($n,18).Formula = "=IF(N${n}=`"`",`"`",IF(N${n}>=85,`"Sangat baik`",IF(N${n}>=70,`"Baik`",IF(N${n}>=55,`"Cukup`",`"Perlu bimbingan`"))))"
  }
  $ws.Cells.Item(8,1).Value2 = "Selisih"; $ws.Cells.Item(8,2).Value2 = "S-B dikurangi S-A"
  foreach ($col in @("H","N","O")) { $ws.Range("${col}8").Formula = "=IF(OR(${col}6=`"`",${col}7=`"`"),`"`",${col}7-${col}6)" }
  $ws.Range("A8:R8").Interior.Color = $GREY; $ws.Range("A8:R8").Font.Italic = $true
  $ws.Range("H6:H8,N6:N8").NumberFormat = "0.0"
  $ws.Range("O6:O8").NumberFormat = "0.00"

  # ---------------- B. Beban kognitif per pertemuan (baris 10-15)
  Section 10 "B. Beban kognitif per pertemuan (angket 16): Paas 1-9; B1-B10 skala 0-10"
  Head 11 @("Kode","Pertemuan","Paas (1-9)","B1","B2","B3","B4","B5","B6","B7","B8","B9","B10","IL (B1-B3)","EL (B4-B6)","GL (B7-B10)")
  $cl = @(@(12,"S-A",1), @(13,"S-A",2), @(14,"S-B",1), @(15,"S-B",2))
  foreach ($r in $cl) {
    $n = $r[0]
    $ws.Cells.Item($n,1).Value2 = $r[1]; $ws.Cells.Item($n,2).Formula = [string]$r[2]
    $ws.Range("C${n}:M${n}").Interior.Color = $YELLOW
    $ws.Cells.Item($n,14).Formula = "=IF(COUNT(D${n}:F${n})=3,AVERAGE(D${n}:F${n}),`"`")"
    $ws.Cells.Item($n,15).Formula = "=IF(COUNT(G${n}:I${n})=3,AVERAGE(G${n}:I${n}),`"`")"
    $ws.Cells.Item($n,16).Formula = "=IF(COUNT(J${n}:M${n})=4,AVERAGE(J${n}:M${n}),`"`")"
  }
  $ws.Range("N12:P15").NumberFormat = "0.00"

  # ---------------- C. Ringkasan beban kognitif (baris 17-21)
  Section 17 "C. Ringkasan beban kognitif (rata-rata 2 pertemuan)"
  Head 18 @("Kode","Perlakuan","Paas","IL","EL","GL","Perubahan Paas P1 ke P2")
  $sum = @(@(19,"S-A","RMT",12,13), @(20,"S-B","RMT + aplikasi",14,15))
  foreach ($r in $sum) {
    $n = $r[0]; $a = $r[3]; $b = $r[4]
    $ws.Cells.Item($n,1).Value2 = $r[1]; $ws.Cells.Item($n,2).Value2 = $r[2]
    $ws.Cells.Item($n,3).Formula = "=IF(COUNT(C${a}:C${b})=0,`"`",AVERAGE(C${a}:C${b}))"
    $ws.Cells.Item($n,4).Formula = "=IF(COUNT(N${a}:N${b})=0,`"`",AVERAGE(N${a}:N${b}))"
    $ws.Cells.Item($n,5).Formula = "=IF(COUNT(O${a}:O${b})=0,`"`",AVERAGE(O${a}:O${b}))"
    $ws.Cells.Item($n,6).Formula = "=IF(COUNT(P${a}:P${b})=0,`"`",AVERAGE(P${a}:P${b}))"
    $ws.Cells.Item($n,7).Formula = "=IF(COUNT(C${a}:C${b})<2,`"`",C${b}-C${a})"
  }
  $ws.Cells.Item(21,1).Value2 = "Selisih"; $ws.Cells.Item(21,2).Value2 = "S-B dikurangi S-A"
  foreach ($col in @("C","D","E","F","G")) { $ws.Range("${col}21").Formula = "=IF(OR(${col}19=`"`",${col}20=`"`"),`"`",${col}20-${col}19)" }
  $ws.Range("A21:G21").Interior.Color = $GREY; $ws.Range("A21:G21").Font.Italic = $true
  $ws.Range("C19:G21").NumberFormat = "0.00"

  # ---------------- D. Cara membaca
  Section 23 "D. Cara membaca hasil"
  $notes = @(
    "N-gain = (post - pre) / (100 - pre): >= 0,7 tinggi; >= 0,3 sedang; < 0,3 rendah (Hake, 1999). Nilai: >= 85 sangat baik; >= 70 baik; >= 55 cukup; < 55 perlu bimbingan.",
    "Paas: makin kecil makin ringan usaha berpikir. EL diharapkan RENDAH; GL diharapkan TINGGI; IL mencerminkan kerumitan materi (diharapkan mirip pada kedua siswa).",
    "Selisih positif pada nilai/N-gain/GL = S-B lebih tinggi. Selisih negatif pada Paas/EL = S-B lebih ringan.",
    "Hanya 2 siswa: hasil bersifat deskriptif (studi kasus), tidak untuk uji statistik atau generalisasi. Dukung dengan lembar observasi dan jawaban terbuka angket."
  )
  for ($i = 0; $i -lt $notes.Count; $i++) { $ws.Cells.Item(24 + $i, 1).Value2 = "- " + $notes[$i] }

  # ---------------- tata letak
  $ws.Columns.Item(1).ColumnWidth = 9
  $ws.Columns.Item(2).ColumnWidth = 16
  for ($c = 3; $c -le 18; $c++) { $ws.Columns.Item($c).ColumnWidth = 10 }
  $ws.Rows.Item(5).RowHeight = 32; $ws.Rows.Item(11).RowHeight = 32; $ws.Rows.Item(18).RowHeight = 32
  foreach ($rg in @("A5:R8","A11:P15","A18:G21")) {
    $b = $ws.Range($rg).Borders
    foreach ($k in 7,8,9,10,11,12) { $b.Item($k).LineStyle = 1; $b.Item($k).Weight = 2; $b.Item($k).Color = BGR "BFBFBF" }
    $ws.Range($rg).VerticalAlignment = -4108
  }
  $ws.Range("C6:R8,C12:P15,C19:G21").HorizontalAlignment = -4108
  $ws.PageSetup.Orientation = 2
  $ws.PageSetup.Zoom = $false; $ws.PageSetup.FitToPagesWide = 1; $ws.PageSetup.FitToPagesTall = $false
  $ws.Activate(); $ws.Range("C6").Select()
  $wb.SaveAs($Out, 51)
  $wb.Close($false)
  "tersimpan: $Out"
} finally {
  $xl.Quit()
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($xl) | Out-Null
}

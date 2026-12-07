# Mengubah HTML hasil make_uji_rmt.py menjadi .docx (dan PDF pemeriksaan) dengan Microsoft Word.
# Pemakaian: powershell -ExecutionPolicy Bypass -File instrumen\skrip\html_ke_docx.ps1 <folder_html> <folder_docx> [<folder_pdf>]
param([string]$HtmlDir, [string]$DocxDir, [string]$PdfDir = "")
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
  foreach ($f in Get-ChildItem $HtmlDir -Filter *.html) {
    $docx = Join-Path $DocxDir ($f.BaseName + ".docx")
    $d = $word.Documents.Open($f.FullName, $false, $true)
    $d.SaveAs2([string]$docx, 16)
    $d.Close([ref]0)
    $d2 = $word.Documents.Open([string]$docx, $false, $true)
    $pages = $d2.ComputeStatistics(2)
    if ($PdfDir) { $d2.ExportAsFixedFormat([string](Join-Path $PdfDir ($f.BaseName + ".pdf")), 17) }
    $d2.Close([ref]0)
    "{0}: {1} halaman" -f $f.BaseName, $pages
  }
} finally {
  $word.Quit([ref]0)
  [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}

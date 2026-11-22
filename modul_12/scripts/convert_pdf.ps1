$word = New-Object -ComObject Word.Application
$word.Visible = $false
$docPath = 'C:\Users\feinn\Desktop\kampus\praktikum\praktik-basis-data\db_simpak\modul_12\dokumentasi\P12_Kelompok_05_Redis.docx'
$pdfPath = 'C:\Users\feinn\Desktop\kampus\praktikum\praktik-basis-data\db_simpak\modul_12\dokumentasi\P12_Kelompok_05_Redis.pdf'
$doc = $word.Documents.Open($docPath)
$doc.SaveAs([ref]$pdfPath, [ref]17)
$doc.Close()
$word.Quit()
Write-Host "PDF generated successfully."

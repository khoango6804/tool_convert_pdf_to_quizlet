$path = 'mln.txt'
$lines = Get-Content -LiteralPath $path
$out = @()
foreach ($l in $lines) {
  $trim = $l.Trim()
  if ($trim -match '^[0-9]+\s*/\s*[0-9]+$') { continue }
  if ($trim -match '^MLN[0-9]+' -or $trim -like '*quizlet.com*' -or $trim -like '*Học trực tuyến*' -or $trim -like '*Hoc trực tuyến*') { continue }
  if ($trim -match '^[A-Da-d]{1,4}$') {
    if ($l -notmatch '^[\t]') { $out += "`t$trim" } else { $out += $l }
    continue
  }
  $out += $l
}
Set-Content -LiteralPath $path -Value $out -Encoding UTF8

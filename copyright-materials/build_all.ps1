$ErrorActionPreference = "Stop"
$OutputEncoding = [Console]::OutputEncoding = [System.Text.UTF8Encoding]::new()

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

$userPath = [System.Environment]::GetEnvironmentVariable('Path', 'User')
$machinePath = [System.Environment]::GetEnvironmentVariable('Path', 'Machine')
$env:Path = "$userPath;$machinePath"

$docs = Get-ChildItem -File -Filter *.tex | Sort-Object Name | ForEach-Object {
  $_.BaseName
}

foreach ($doc in $docs) {
  Write-Host "Compiling $doc.tex"
  xelatex -interaction=nonstopmode "$doc.tex" | Out-Null
  xelatex -interaction=nonstopmode "$doc.tex" | Out-Null

  if (Test-Path "$doc.pdf") {
    $size = (Get-Item "$doc.pdf").Length
    Write-Host "  -> $doc.pdf ($size bytes)"
  } else {
    Write-Host "  !! $doc.tex compile failed"
  }

  Remove-Item "$doc.aux","$doc.log","$doc.out","$doc.toc","$doc.fls","$doc.fdb_latexmk" -ErrorAction SilentlyContinue
}

Write-Host ""
Write-Host "If source program PDF page count is not exactly 60, regenerate source with adjusted --front-lines / --back-lines."

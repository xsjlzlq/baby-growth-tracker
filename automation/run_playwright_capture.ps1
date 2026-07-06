$ErrorActionPreference = 'Stop'

$repoRoot = Split-Path -Parent $PSScriptRoot
$apiDir = Join-Path $repoRoot 'baby_growth_api'
$frontendDir = Join-Path $repoRoot 'baby_growth_frontend'
$materialsDir = Join-Path $repoRoot 'copyright-materials'
$logsDir = Join-Path $repoRoot 'automation\logs'
$dbPath = Join-Path $apiDir 'playwright_capture.db'
$backendLog = Join-Path $logsDir 'backend.stdout.log'
$backendErrLog = Join-Path $logsDir 'backend.stderr.log'
$frontendLog = Join-Path $logsDir 'frontend.stdout.log'
$frontendErrLog = Join-Path $logsDir 'frontend.stderr.log'
$backendBaseUrl = 'http://127.0.0.1:8003'
$frontendBaseUrl = 'http://127.0.0.1:8080'

New-Item -ItemType Directory -Force -Path $logsDir | Out-Null

if (Test-Path $dbPath) {
  Remove-Item -LiteralPath $dbPath -Force
}

$env:SQLALCHEMY_DATABASE_URI = 'sqlite:///./playwright_capture.db'
python (Join-Path $repoRoot 'automation\init_sqlite_db.py')
if ($LASTEXITCODE -ne 0) {
  throw "Database initialization failed with exit code $LASTEXITCODE"
}

function Wait-HttpReady {
  param(
    [string]$Url,
    [int]$TimeoutSeconds = 180
  )

  $deadline = (Get-Date).AddSeconds($TimeoutSeconds)
  while ((Get-Date) -lt $deadline) {
    try {
      $null = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 5
      return
    } catch {
      Start-Sleep -Seconds 2
    }
  }

  throw "Timed out waiting for $Url"
}

function Stop-ProcessTree {
  param([System.Diagnostics.Process]$Process)

  if ($null -ne $Process -and -not $Process.HasExited) {
    taskkill /PID $Process.Id /T /F | Out-Null
  }
}

$backendCommand = '$env:SQLALCHEMY_DATABASE_URI=''sqlite:///./playwright_capture.db''; $env:PYTHONUTF8=''1''; python -m uvicorn app.main:app --host 127.0.0.1 --port 8003'
$frontendCommand = 'npx.cmd vue-cli-service serve --host 127.0.0.1 --port 8080'

$backendProcess = $null
$frontendProcess = $null

try {
  $backendProcess = Start-Process powershell `
    -ArgumentList '-NoLogo', '-NoProfile', '-Command', $backendCommand `
    -WorkingDirectory $apiDir `
    -WindowStyle Hidden `
    -RedirectStandardOutput $backendLog `
    -RedirectStandardError $backendErrLog `
    -PassThru

  $frontendProcess = Start-Process powershell `
    -ArgumentList '-NoLogo', '-NoProfile', '-Command', $frontendCommand `
    -WorkingDirectory $frontendDir `
    -WindowStyle Hidden `
    -RedirectStandardOutput $frontendLog `
    -RedirectStandardError $frontendErrLog `
    -PassThru

  Wait-HttpReady -Url "$backendBaseUrl/"
  Wait-HttpReady -Url "$frontendBaseUrl/"

  $env:BACKEND_BASE_URL = "$backendBaseUrl/api/v1/"
  $env:FRONTEND_BASE_URL = $frontendBaseUrl
  node (Join-Path $repoRoot 'automation\capture_manual_screenshots.mjs')
  if ($LASTEXITCODE -ne 0) {
    throw "Playwright capture failed with exit code $LASTEXITCODE"
  }

  Push-Location $materialsDir
  try {
    & powershell -ExecutionPolicy Bypass -File .\build_all.ps1
    if ($LASTEXITCODE -ne 0) {
      throw "PDF rebuild failed with exit code $LASTEXITCODE"
    }
  } finally {
    Pop-Location
  }
} finally {
  Stop-ProcessTree -Process $frontendProcess
  Stop-ProcessTree -Process $backendProcess
}

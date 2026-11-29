param()

$ErrorActionPreference = 'Stop'

function Info($msg) { Write-Host "[INFO]  $msg" }
function Ok($msg)   { Write-Host "[OK]    $msg" }

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Push-Location $scriptDir

$pythonCmd = 'python'
if (-not (Get-Command $pythonCmd -ErrorAction SilentlyContinue)) {
  throw "Python 3.11+ is required but was not found in PATH."
}

$venvDir = Join-Path $scriptDir '.venv'
if (-not (Test-Path $venvDir)) {
  Info "Creating virtual environment in $venvDir"
  & $pythonCmd -m venv $venvDir
} else {
  Info "Reusing existing virtual environment: $venvDir"
}

$python = Join-Path $venvDir 'Scripts\python.exe'
if (-not (Test-Path $python)) {
  throw "Failed to locate python inside the virtualenv."
}

Info 'Upgrading pip'
& $python -m pip install --upgrade pip --quiet

if (-not $env:HOMELAB_PYPI_URL) {
  $env:HOMELAB_PYPI_URL = 'https://github.com/macmattes-homelab/api/packages/HomeLab/pypi/simple/'
}
Info "Installing homelab from $env:HOMELAB_PYPI_URL"
& $python -m pip install `
  --index-url $env:HOMELAB_PYPI_URL `
  --extra-index-url https://pypi.org/simple `
  homelab --quiet
Ok 'homelab installed'

Info 'Installing dev dependencies'
& $python -m pip install pytest pytest-cov ruff --quiet
Ok 'Dev dependencies installed'

$reqFile = Join-Path $scriptDir 'requirements.txt'
if ((Test-Path $reqFile) -and (Get-Item $reqFile).Length -gt 0) {
  Info 'Installing requirements.txt'
  & $python -m pip install -r $reqFile --quiet
  Ok 'requirements.txt installed'
}

if ((-not (Test-Path '.env')) -and (Test-Path '.env.template')) {
  Info 'Generating .env from .env.template'
  Copy-Item -Path '.env.template' -Destination '.env'
  Ok '.env created'
}

Ok 'Bootstrap finished!'
Write-Host "• Activate: .\.venv\Scripts\Activate.ps1"
Write-Host "• Tests:    pytest"

Pop-Location

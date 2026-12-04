$ErrorActionPreference = 'Stop'
$root = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
Set-Location $root

$pythonCommand = Get-Command python -ErrorAction SilentlyContinue
$pythonWorks = $false
if ($pythonCommand) {
    try {
        & python -c "import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)" *> $null
        $pythonWorks = ($LASTEXITCODE -eq 0)
    } catch {
        $pythonWorks = $false
    }
}
if (-not $pythonWorks) {
    $pyLauncher = Get-Command py -ErrorAction SilentlyContinue
    if ($pyLauncher) {
        $python = 'py'
        $pythonArgs = @('-3')
    } else {
        throw 'Python 3.10 or newer is required. Install Python and try again.'
    }
} else {
    $python = 'python'
    $pythonArgs = @()
}

& $python @pythonArgs -c "import sys; print(f'Using Python {sys.version.split()[0]}'); assert sys.version_info >= (3, 10), 'Python 3.10 or newer is required.'"
if ($LASTEXITCODE -ne 0) { throw 'Python version check failed.' }

$venvPython = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path $venvPython)) {
    & $python @pythonArgs -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the virtual environment.' }
}

& $venvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw 'Could not upgrade pip.' }
& $venvPython -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Could not install project requirements.' }
& $venvPython -m pip check
if ($LASTEXITCODE -ne 0) { throw 'Dependency check failed.' }

if (-not (Test-Path '.env')) {
    Copy-Item '.env.copy' '.env'
    Write-Host 'Created .env from .env.copy. Add credentials for your chosen provider before running API examples.'
} else {
    Write-Host 'Keeping existing .env file.'
}

Write-Host ''
Write-Host 'Setup complete. Activate the environment with:'
Write-Host '  .\.venv\Scripts\Activate.ps1'
Write-Host 'Then open 00-course-setup/README.md and configure the provider needed for your lesson.'

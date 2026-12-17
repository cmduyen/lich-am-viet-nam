#!/usr/bin/env pwsh
$ErrorActionPreference = 'Stop'

$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Push-Location $RepoRoot

try {
    Write-Host "Running verification for lich-am-viet-nam..." -ForegroundColor Cyan

    $VenvPython = Join-Path $RepoRoot ".venv\Scripts\python.exe"
    if (Test-Path $VenvPython) {
        $Py = $VenvPython
    } elseif (Get-Command python -ErrorAction SilentlyContinue) {
        $Py = "python"
    } elseif (Get-Command py -ErrorAction SilentlyContinue) {
        $Py = "py"
    } else {
        throw "Python interpreter not found."
    }

    Write-Host "1. Checking Python syntax..." -ForegroundColor DarkCyan
    & $Py -m py_compile main.py generate_all.py
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "2. Running unit tests..." -ForegroundColor DarkCyan
    & $Py -m unittest discover -s tests
    if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }

    Write-Host "3. Checking docs for broken vault links..." -ForegroundColor DarkCyan
    $Leaks = Get-ChildItem "*.md", "docs\*.md", "llms.txt" -ErrorAction SilentlyContinue |
        Select-String -Pattern "khu%20vực|\[20\]"
    if ($Leaks) {
        $Leaks | ForEach-Object { Write-Error "Broken vault link in $($_.Path):$($_.LineNumber)" }
        exit 1
    }

    Write-Host "Verification passed!" -ForegroundColor Green
    exit 0
}
finally {
    Pop-Location
}

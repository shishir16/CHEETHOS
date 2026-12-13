#Requires -Version 5.1
$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

function Get-CheethosPython {
    $candidates = @(
        (Join-Path $PSScriptRoot ".venv\Scripts\python.exe"),
        (Join-Path $PSScriptRoot "venv\Scripts\python.exe")
    )
    foreach ($path in $candidates) {
        if (Test-Path $path) {
            return $path
        }
    }
    if (Get-Command py -ErrorAction SilentlyContinue) {
        return "py"
    }
    if (Get-Command python -ErrorAction SilentlyContinue) {
        return "python"
    }
    throw "Python not found. Install Python 3.10+ and run the install steps in README.md."
}

$python = Get-CheethosPython
if ($python -eq "py") {
    & py -3 -m cheethos @args
} else {
    & $python -m cheethos @args
}
exit $LASTEXITCODE

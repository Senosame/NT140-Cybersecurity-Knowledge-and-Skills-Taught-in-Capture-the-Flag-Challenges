param(
    [int]$Port = 5000,
    [switch]$OpenBrowser
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$appPath = Join-Path $scriptDir "app.py"

Write-Host "Khoi dong NT140 Demo Web tai http://127.0.0.1:$Port ..." -ForegroundColor Cyan
if ($OpenBrowser) {
    Start-Job -ScriptBlock {
        param($url)
        Start-Sleep -Seconds 2
        Start-Process $url
    } -ArgumentList "http://127.0.0.1:$Port" | Out-Null
}

python -B $appPath --host 127.0.0.1 --port $Port

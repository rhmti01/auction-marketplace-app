param(
    [Parameter(Mandatory = $true)][string]$DatabaseName,
    [Parameter(Mandatory = $true)][string]$MediaRoot,
    [switch]$AllowDefaultDatabase
)

$ErrorActionPreference = 'Stop'
$env:DJANGO_SETTINGS_MODULE = 'config.demo_settings'
$env:DEMO_DATABASE_NAME = $DatabaseName
$env:DEMO_MEDIA_ROOT = $MediaRoot
if ($AllowDefaultDatabase) {
    $env:DEMO_ALLOW_DEFAULT_DATABASE = '1'
} else {
    $env:DEMO_ALLOW_DEFAULT_DATABASE = '0'
}
Set-Location -LiteralPath $PSScriptRoot
& (Join-Path $PSScriptRoot '..\venv\Scripts\python.exe') manage.py finalize_due_auctions
exit $LASTEXITCODE

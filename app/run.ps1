$ErrorActionPreference = "Stop"

Set-Location $PSScriptRoot

docker compose run --build --rm xqr-gen

if ($LASTEXITCODE -ne 0) {
    Write-Error "QR Generator execution failed."
    exit $LASTEXITCODE
}

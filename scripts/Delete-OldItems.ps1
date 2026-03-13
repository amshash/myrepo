param(
    [Parameter(Mandatory = $false)]
    [string]$Path = ".",

    [Parameter(Mandatory = $false)]
    [int]$Days = 90,

    [switch]$IncludeHidden,
    [switch]$Recurse,
    [switch]$WhatIf
)

$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $Path)) {
    throw "The path '$Path' does not exist."
}

$cutoffDate = (Get-Date).AddDays(-$Days)
Write-Host "Deleting items in '$Path' older than $Days days (before $cutoffDate)..."

$items = Get-ChildItem -LiteralPath $Path -Force:$IncludeHidden -Recurse:$Recurse |
    Sort-Object FullName -Descending

foreach ($item in $items) {
    if ($item.LastWriteTime -lt $cutoffDate) {
        if ($item.PSIsContainer) {
            # Remove only if directory is empty to avoid accidental recursive deletion.
            $hasChildren = Get-ChildItem -LiteralPath $item.FullName -Force:$IncludeHidden -ErrorAction SilentlyContinue | Select-Object -First 1
            if (-not $hasChildren) {
                Remove-Item -LiteralPath $item.FullName -Force -WhatIf:$WhatIf
            }
        }
        else {
            Remove-Item -LiteralPath $item.FullName -Force -WhatIf:$WhatIf
        }
    }
}

Write-Host "Cleanup complete."

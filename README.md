# myrepo

## PowerShell cleanup script

This repository includes `scripts/Delete-OldItems.ps1`, a PowerShell script to delete files (and empty folders) older than 90 days by default.

### Usage

```powershell
# Preview what would be deleted
./scripts/Delete-OldItems.ps1 -Path "C:\Temp" -Days 90 -Recurse -WhatIf

# Perform deletion
./scripts/Delete-OldItems.ps1 -Path "C:\Temp" -Days 90 -Recurse
```

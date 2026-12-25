$ErrorActionPreference = "Stop"
$roots = @("$env:USERPROFILE\AppData\Local\Python\pythoncore-*\python.exe", "$env:USERPROFILE\AppData\Local\Programs\Python\Python3*\python.exe")
$python = Get-Command python.exe -ErrorAction SilentlyContinue | Where-Object { $_.Source -notmatch 'WindowsApps' } | Select-Object -First 1 -ExpandProperty Source
if (-not $python) { $python = Get-ChildItem -Path $roots -ErrorAction SilentlyContinue | Sort-Object FullName -Descending | Select-Object -First 1 -ExpandProperty FullName }
if (-not $python) { throw 'Python 3.10+ diperlukan. Jalankan python -X utf8 tools/vfx.py langsung dari interpreter lokal.' }
& $python -B -X utf8 "$PSScriptRoot/tools/vfx.py" @args
exit $LASTEXITCODE

param([string] $ResultsPath)

$ErrorActionPreference = 'Stop'
if (-not $ResultsPath) {
    Write-Host 'Im Explorer den Ordner paperless-ki\results im Austausch oeffnen.'
    Write-Host 'Dort den Pfad aus der Adresszeile kopieren und nur hier einfuegen.'
    $ResultsPath = Read-Host 'Ergebnisordner'
    if (-not $ResultsPath) { Write-Host 'Einrichtung abgebrochen.'; exit 1 }
}
$taskName = 'Paperless-KI-Wachhalten'
$installDir = Join-Path $env:LOCALAPPDATA 'PaperlessKI'
$source = Join-Path $PSScriptRoot 'keep-awake.ps1'
if (-not (Test-Path -LiteralPath $ResultsPath -PathType Container)) {
    throw 'Der Ergebnisordner im Austausch ist nicht erreichbar. Windows-Netzlaufwerk zuerst verbinden.'
}
if (Get-ScheduledTask -TaskName $taskName -ErrorAction SilentlyContinue) {
    throw 'Die Aufgabe existiert bereits. Vorhandene Installation prüfen; nichts wurde überschrieben.'
}
if (Test-Path -LiteralPath $installDir) {
    throw 'Das Zielverzeichnis existiert bereits. Vorhandene Installation prüfen; nichts wurde überschrieben.'
}
if ($ResultsPath.Contains('"') -or $ResultsPath.Contains("`r") -or $ResultsPath.Contains("`n")) {
    throw 'Der Pfad enthält unzulässige Zeichen.'
}
New-Item -ItemType Directory -Path $installDir | Out-Null
Copy-Item -LiteralPath $source -Destination (Join-Path $installDir 'keep-awake.ps1')
$scriptPath = Join-Path $installDir 'keep-awake.ps1'
$configPath = Join-Path $installDir 'config.json'
@{ ResultsPath=$ResultsPath } | ConvertTo-Json -Compress | Set-Content -LiteralPath $configPath -Encoding UTF8
$arguments = '--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File "{0}" -ConfigPath "{1}"' -f $scriptPath,$configPath
$action = New-ScheduledTaskAction -Execute (Join-Path $env:SystemRoot 'System32\conhost.exe') -Argument $arguments
$userId = [System.Security.Principal.WindowsIdentity]::GetCurrent().Name
$trigger = New-ScheduledTaskTrigger -AtLogOn -User $userId
$principal = New-ScheduledTaskPrincipal -UserId $userId -LogonType Interactive -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)
Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Principal $principal -Settings $settings | Out-Null
Start-ScheduledTask -TaskName $taskName
Write-Host 'Aufgabe eingerichtet. Status im Windows-Infobereich prüfen.'

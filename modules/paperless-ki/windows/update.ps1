# Aktualisierung nur nach Abschluss aller KI-Analysen ausführen.
$ErrorActionPreference = 'Stop'
$taskName = 'Paperless-KI-Wachhalten'
$task = Get-ScheduledTask -TaskName $taskName -ErrorAction Stop
if ($task.State -eq 'Running') {
    throw 'Die Aufgabe läuft. Erst nach Ende aller Analysen stoppen und erneut ausführen.'
}
$installDir = Join-Path $env:LOCALAPPDATA 'PaperlessKI'
$configPath = Join-Path $installDir 'config.json'
$target = Join-Path $installDir 'keep-awake.ps1'
$source = Join-Path $PSScriptRoot 'keep-awake.ps1'
if (-not (Test-Path -LiteralPath $configPath -PathType Leaf) -or
    -not (Test-Path -LiteralPath $target -PathType Leaf) -or
    -not (Test-Path -LiteralPath $source -PathType Leaf)) {
    throw 'Bestehende Installation oder neue Helferdatei nicht gefunden. Keine Änderung durchgeführt.'
}
$settings = New-ScheduledTaskSettingsSet -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1)
Copy-Item -LiteralPath $source -Destination $target -Force
$arguments = '--headless powershell.exe -NoProfile -ExecutionPolicy Bypass -File "{0}" -ConfigPath "{1}"' -f $target,$configPath
$action = New-ScheduledTaskAction -Execute (Join-Path $env:SystemRoot 'System32\conhost.exe') -Argument $arguments
Set-ScheduledTask -TaskName $taskName -Settings $settings -Action $action | Out-Null
Start-ScheduledTask -TaskName $taskName
Write-Host 'Helfer aktualisiert und gestartet. Symbol und Status im Infobereich prüfen.'

param(
    [string] $ResultsPath,
    [string] $ConfigPath,
    [switch] $ConsoleStatus
)

# Läuft in der angemeldeten Benutzersitzung. Keine Kennwörter oder Dokumentdaten.
if ($ConfigPath) {
    $ResultsPath = (Get-Content -LiteralPath $ConfigPath -Raw -Encoding UTF8 | ConvertFrom-Json).ResultsPath
}
if (-not $ResultsPath) { throw 'Der lokale Ergebnispfad ist nicht konfiguriert.' }
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
if (-not ('PaperlessKeepAwake' -as [type])) {
    Add-Type -TypeDefinition @'
using System;
using System.Runtime.InteropServices;
public static class PaperlessKeepAwake {
    [DllImport("kernel32.dll", SetLastError=true)]
    public static extern uint SetThreadExecutionState(uint flags);
}
'@
}

$script:currentStatus = ''
$script:holding = $false
$script:activityPath = Join-Path $ResultsPath '.wake'
$script:icon = New-Object System.Windows.Forms.NotifyIcon
$script:icon.Icon = [System.Drawing.SystemIcons]::Application
$script:icon.Visible = $true
$menu = New-Object System.Windows.Forms.ContextMenuStrip
[void]$menu.Items.Add('Wachhalten beenden', $null, [EventHandler]{
    [System.Windows.Forms.Application]::Exit()
})
$script:icon.ContextMenuStrip = $menu

function Set-Status([string] $Message) {
    $script:icon.Text = 'Paperless KI: ' + $Message
    if ($script:currentStatus -ne $Message) {
        $script:currentStatus = $Message
        if ($ConsoleStatus) { Write-Host ('Paperless KI: ' + $Message) }
    }
}

function Release-Awake {
    if ($script:holding) {
        [void][PaperlessKeepAwake]::SetThreadExecutionState([uint32]2147483648)
        $script:holding = $false
    }
}

function Poll-Activity {
    try {
        if (-not (Test-Path -LiteralPath $ResultsPath -PathType Container)) {
            Release-Awake
            Set-Status 'Austausch nicht erreichbar'
            return
        }
        if (-not (Test-Path -LiteralPath $script:activityPath -PathType Container)) {
            Release-Awake
            Set-Status 'bereit'
            return
        }
        $now = [DateTimeOffset]::UtcNow.ToUnixTimeSeconds()
        $active = @{}
        foreach ($file in Get-ChildItem -LiteralPath $script:activityPath -Filter '*.lease.json' -File -ErrorAction Stop) {
            if ($file.Name -notmatch '^([a-f0-9]{32})\.([0-9]+)\.lease\.json$') { continue }
            $id = $Matches[1]
            $sequence = [long]$Matches[2]
            try {
                $lease = Get-Content -LiteralPath $file.FullName -Raw -Encoding UTF8 -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
                if ($lease.sequence -isnot [int] -and $lease.sequence -isnot [long]) { continue }
                if ($lease.sequence -eq $sequence -and $lease.expires -gt $now -and $lease.expires -le ($now + 120)) {
                    if (-not $active.ContainsKey($id) -or $active[$id] -lt $sequence) { $active[$id] = $sequence }
                }
            } catch { continue }
        }
        if ($active.Count -eq 0) {
            Release-Awake
            Set-Status 'bereit'
            return
        }
        # ES_CONTINUOUS | ES_SYSTEM_REQUIRED: display is allowed to sleep.
        $result = [PaperlessKeepAwake]::SetThreadExecutionState([uint32]2147483649)
        if ($result -eq 0) {
            Release-Awake
            Set-Status 'Fehler bei Standby-Sperre'
            return
        }
        $script:holding = $true
        foreach ($id in $active.Keys) {
            $ack = Join-Path $script:activityPath ($id + '.ack.json')
            $temp = Join-Path $script:activityPath ($id + '.ack.' + [guid]::NewGuid().ToString('N') + '.tmp')
            try {
                $json = @{ state='active'; sequence=$active[$id] } | ConvertTo-Json -Compress
                [System.IO.File]::WriteAllText($temp, $json, (New-Object System.Text.UTF8Encoding($false)))
                Move-Item -LiteralPath $temp -Destination $ack -Force -ErrorAction Stop
            } finally {
                if (Test-Path -LiteralPath $temp) { Remove-Item -LiteralPath $temp -Force -ErrorAction SilentlyContinue }
            }
        }
        Set-Status 'Standby-Sperre aktiv'
    } catch {
        Release-Awake
        Set-Status 'Austausch oder Bestätigung fehlerhaft'
    }
}

$timer = New-Object System.Windows.Forms.Timer
$timer.Interval = 3000
$timer.Add_Tick({ Poll-Activity })
$timer.Start()
Set-Status 'wird geprüft'
try {
    Poll-Activity
    [System.Windows.Forms.Application]::Run()
} finally {
    $timer.Stop()
    Release-Awake
    $script:icon.Visible = $false
    $script:icon.Dispose()
    $timer.Dispose()
    $menu.Dispose()
}

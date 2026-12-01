$ErrorActionPreference = "Stop"

$SrcDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$DestDir = Join-Path $HOME ".skills\khatt-predict3"

New-Item -ItemType Directory -Force $DestDir | Out-Null
Copy-Item (Join-Path $SrcDir "SKILL.md"), (Join-Path $SrcDir "gen.py") $DestDir -Force

$Targets = @(
    (Join-Path $HOME ".gemini\config\skills\khatt-predict3"),
    (Join-Path $HOME ".gemini\antigravity\skills\khatt-predict3"),
    (Join-Path $HOME ".claude\skills\khatt-predict3"),
    (Join-Path $HOME ".agents\skills\khatt-predict3"),
    (Join-Path $HOME ".cursor\skills\khatt-predict3")
)

foreach ($Target in $Targets) {
    $Parent = Split-Path -Parent $Target
    New-Item -ItemType Directory -Force $Parent | Out-Null
    if (Test-Path $Target) { Remove-Item $Target -Recurse -Force }
    Copy-Item $DestDir $Target -Recurse -Force -Exclude ".env"
}

Write-Host "Installed khatt-predict3 -> Antigravity, Claude Code, Codex CLI, and Cursor"

$ErrorActionPreference = "Stop"

$repoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$source = Join-Path $repoRoot "skills\ecommerce-detail-page"
$skillsRoot = Join-Path $HOME ".codex\skills"
$destination = Join-Path $skillsRoot "ecommerce-detail-page"

if (-not (Test-Path $source)) {
  throw "Skill source not found: $source"
}

New-Item -ItemType Directory -Force -Path $skillsRoot | Out-Null
Copy-Item -Recurse -Force -Path $source -Destination $destination

Write-Host "Installed ecommerce-detail-page skill to $destination"

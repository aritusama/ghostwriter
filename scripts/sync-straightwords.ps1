param(
  [string]$UpstreamPath,
  [switch]$Check,
  [switch]$SyncCodexCache,
  [switch]$RebuildGhcpZip
)

$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..")
if (-not $UpstreamPath) {
  $UpstreamPath = Join-Path $Root "straightwords-release"
}
$Upstream = Resolve-Path $UpstreamPath
$SourceFile = Join-Path $Upstream "straightwords.md"

if (-not (Test-Path -LiteralPath $SourceFile)) {
  throw "Missing upstream straightwords.md at $SourceFile"
}

$Status = git -C $Upstream status --short
if ($Status) {
  throw "Upstream Straightwords checkout has uncommitted changes. Commit or stash them before syncing."
}

$Commit = (git -C $Upstream rev-parse HEAD).Trim()
$Tag = (git -C $Upstream describe --tags --always --dirty).Trim()
$VersionLine = (Select-String -LiteralPath $SourceFile -Pattern '^Version\s+(.+?)\.\s+Last updated' | Select-Object -First 1)
if (-not $VersionLine) {
  throw "Could not find Straightwords version line."
}
$Version = $VersionLine.Matches[0].Groups[1].Value
$Hash = (Get-FileHash -LiteralPath $SourceFile -Algorithm SHA256).Hash.ToLowerInvariant()

$Destinations = @(
  (Join-Path $Root "source\core\straightwords.md"),
  (Join-Path $Root "packages\codex-plugin\references\core\straightwords.md"),
  (Join-Path $Root "packages\ghcp\.agents\skills\ghostwriter\references\core\straightwords.md"),
  (Join-Path $Root "packages\ghcp\.agents\skills\straightwords\references\straightwords.md")
)

if ($SyncCodexCache) {
  $CacheFile = "C:\Users\Work\.codex\plugins\cache\local-ghostwriter\ghostwriter\0.1.0\references\core\straightwords.md"
  if (Test-Path -LiteralPath (Split-Path -Parent $CacheFile)) {
    $Destinations += $CacheFile
  }
}

$StandaloneSkill = Join-Path $Upstream "skills\straightwords\SKILL.md"
$GhcpStraightwordsSkill = Join-Path $Root "packages\ghcp\.agents\skills\straightwords\SKILL.md"

if ($Check) {
  foreach ($Destination in $Destinations) {
    if (-not (Test-Path -LiteralPath $Destination)) {
      throw "Missing synced Straightwords copy: $Destination"
    }
    $DestinationHash = (Get-FileHash -LiteralPath $Destination -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($DestinationHash -ne $Hash) {
      throw "Straightwords copy is out of sync: $Destination"
    }
  }
  if (Test-Path -LiteralPath $GhcpStraightwordsSkill) {
    $SkillHash = (Get-FileHash -LiteralPath $StandaloneSkill -Algorithm SHA256).Hash.ToLowerInvariant()
    $GhcpSkillHash = (Get-FileHash -LiteralPath $GhcpStraightwordsSkill -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($SkillHash -ne $GhcpSkillHash) {
      throw "GHCP standalone straightwords skill is out of sync."
    }
  }
  $Lock = Get-Content -LiteralPath (Join-Path $Root "straightwords.lock.json") -Raw | ConvertFrom-Json
  if ($Lock.commit -ne $Commit -or $Lock.tag -ne $Tag -or $Lock.version -ne $Version -or $Lock.sha256 -ne $Hash) {
    throw "straightwords.lock.json does not match upstream checkout."
  }
  Write-Host "Straightwords sync check passed: $Tag $Commit"
  exit 0
}

foreach ($Destination in $Destinations) {
  Copy-Item -LiteralPath $SourceFile -Destination $Destination -Force
}
Copy-Item -LiteralPath $StandaloneSkill -Destination $GhcpStraightwordsSkill -Force

$LockObject = [ordered]@{
  name = "straightwords"
  source = "https://github.com/aritusama/straightwords"
  tag = $Tag
  version = $Version
  commit = $Commit
  sha256 = $Hash
  source_file = "straightwords.md"
  synced_at = (Get-Date -Format "yyyy-MM-dd")
  policy = "The standalone straightwords repository is the source of truth. Ghostwriter vendors a pinned snapshot and must not edit bundled Straightwords copies directly."
}
$LockObject | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $Root "straightwords.lock.json") -Encoding UTF8

if ($RebuildGhcpZip) {
  $Dist = Join-Path $Root "dist"
  if (-not (Test-Path -LiteralPath $Dist)) {
    New-Item -ItemType Directory -Path $Dist | Out-Null
  }
  $Zip = Join-Path $Dist "GHCP Ghostwriter.zip"
  if (Test-Path -LiteralPath $Zip) {
    Remove-Item -LiteralPath $Zip -Force
  }
  Compress-Archive -LiteralPath (Join-Path $Root "packages\ghcp\.github"), (Join-Path $Root "packages\ghcp\.agents") -DestinationPath $Zip -CompressionLevel Optimal
}

Write-Host "Synced Straightwords $Tag ($Version) from $Commit"

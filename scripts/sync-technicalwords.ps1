param(
  [string]$UpstreamPath,
  [switch]$Check,
  [switch]$SyncCodexCache,
  [switch]$RebuildGhcpZip
)

$ErrorActionPreference = "Stop"

$Root = Resolve-Path (Join-Path $PSScriptRoot "..")
if (-not $UpstreamPath) {
  $UpstreamPath = Join-Path (Split-Path $Root -Parent) "technicalwords"
}
$Upstream = Resolve-Path $UpstreamPath
$SourceFile = Join-Path $Upstream "technicalwords.md"

if (-not (Test-Path -LiteralPath $SourceFile)) {
  throw "Missing upstream technicalwords.md at $SourceFile"
}

$Status = git -C $Upstream status --short
if ($Status) {
  throw "Upstream Technicalwords checkout has uncommitted changes. Commit or stash them before syncing."
}

$Commit = (git -C $Upstream rev-parse HEAD).Trim()
$Tag = (git -C $Upstream describe --tags --always --dirty).Trim()
$VersionLine = Select-String -LiteralPath $SourceFile -Pattern '^Version\s+(.+?)\.\s+Last updated' | Select-Object -First 1
if (-not $VersionLine) {
  throw "Could not find Technicalwords version line."
}
$Version = $VersionLine.Matches[0].Groups[1].Value
$Hash = (Get-FileHash -LiteralPath $SourceFile -Algorithm SHA256).Hash.ToLowerInvariant()

$Mappings = @(
  @{ Source = $SourceFile; Destination = Join-Path $Root "source\core\technicalwords.md" },
  @{ Source = $SourceFile; Destination = Join-Path $Root "packages\codex-plugin\references\core\technicalwords.md" },
  @{ Source = $SourceFile; Destination = Join-Path $Root "packages\ghcp\.agents\skills\ghostwriter\references\core\technicalwords.md" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\SKILL.md"; Destination = Join-Path $Root "packages\codex-plugin\skills\technicalwords\SKILL.md" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\agents\openai.yaml"; Destination = Join-Path $Root "packages\codex-plugin\skills\technicalwords\agents\openai.yaml" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\references\technicalwords.md"; Destination = Join-Path $Root "packages\codex-plugin\skills\technicalwords\references\technicalwords.md" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\references\asd-ste100-review.md"; Destination = Join-Path $Root "packages\codex-plugin\skills\technicalwords\references\asd-ste100-review.md" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\SKILL.md"; Destination = Join-Path $Root "packages\ghcp\.agents\skills\technicalwords\SKILL.md" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\references\technicalwords.md"; Destination = Join-Path $Root "packages\ghcp\.agents\skills\technicalwords\references\technicalwords.md" },
  @{ Source = Join-Path $Upstream "skills\technicalwords\references\asd-ste100-review.md"; Destination = Join-Path $Root "packages\ghcp\.agents\skills\technicalwords\references\asd-ste100-review.md" }
)

$CacheRoot = "C:\Users\Work\.codex\plugins\cache\local-ghostwriter\ghostwriter\0.1.0"
if ($SyncCodexCache -and (Test-Path -LiteralPath $CacheRoot)) {
  $Mappings += @(
    @{ Source = $SourceFile; Destination = Join-Path $CacheRoot "references\core\technicalwords.md" },
    @{ Source = Join-Path $Upstream "skills\technicalwords\SKILL.md"; Destination = Join-Path $CacheRoot "skills\technicalwords\SKILL.md" },
    @{ Source = Join-Path $Upstream "skills\technicalwords\agents\openai.yaml"; Destination = Join-Path $CacheRoot "skills\technicalwords\agents\openai.yaml" },
    @{ Source = Join-Path $Upstream "skills\technicalwords\references\technicalwords.md"; Destination = Join-Path $CacheRoot "skills\technicalwords\references\technicalwords.md" },
    @{ Source = Join-Path $Upstream "skills\technicalwords\references\asd-ste100-review.md"; Destination = Join-Path $CacheRoot "skills\technicalwords\references\asd-ste100-review.md" }
  )
}

$StalePaths = @(
  (Join-Path $Root "source\core\technical-english.md"),
  (Join-Path $Root "packages\codex-plugin\references\core\technical-english.md"),
  (Join-Path $Root "packages\ghcp\.agents\skills\ghostwriter\references\core\technical-english.md"),
  (Join-Path $Root "packages\codex-plugin\skills\simplified-technical-english"),
  (Join-Path $Root "packages\ghcp\.agents\skills\simplified-technical-english")
)
if ($SyncCodexCache) {
  $StalePaths += (Join-Path $CacheRoot "references\core\technical-english.md")
  $StalePaths += (Join-Path $CacheRoot "skills\simplified-technical-english")
}

foreach ($StalePath in $StalePaths) {
  if (Test-Path -LiteralPath $StalePath) {
    throw "Stale embedded technical-English path remains: $StalePath"
  }
}

if ($Check) {
  foreach ($Mapping in $Mappings) {
    if (-not (Test-Path -LiteralPath $Mapping.Destination)) {
      throw "Missing synced Technicalwords copy: $($Mapping.Destination)"
    }
    $SourceHash = (Get-FileHash -LiteralPath $Mapping.Source -Algorithm SHA256).Hash.ToLowerInvariant()
    $DestinationHash = (Get-FileHash -LiteralPath $Mapping.Destination -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($SourceHash -ne $DestinationHash) {
      throw "Technicalwords copy is out of sync: $($Mapping.Destination)"
    }
  }
  $Lock = Get-Content -LiteralPath (Join-Path $Root "technicalwords.lock.json") -Raw | ConvertFrom-Json
  if ($Lock.commit -ne $Commit -or $Lock.tag -ne $Tag -or $Lock.version -ne $Version -or $Lock.sha256 -ne $Hash) {
    throw "technicalwords.lock.json does not match upstream checkout."
  }
  Write-Host "Technicalwords sync check passed: $Tag $Commit"
  exit 0
}

foreach ($Mapping in $Mappings) {
  $Parent = Split-Path -Parent $Mapping.Destination
  if (-not (Test-Path -LiteralPath $Parent)) {
    New-Item -ItemType Directory -Path $Parent -Force | Out-Null
  }
  Copy-Item -LiteralPath $Mapping.Source -Destination $Mapping.Destination -Force
}

$LockObject = [ordered]@{
  name = "technicalwords"
  source = "https://github.com/aritusama/technicalwords"
  tag = $Tag
  version = $Version
  commit = $Commit
  sha256 = $Hash
  source_file = "technicalwords.md"
  synced_at = (Get-Date -Format "yyyy-MM-dd")
  policy = "The standalone technicalwords repository is the source of truth. Ghostwriter vendors a pinned snapshot and must not edit bundled Technicalwords copies directly."
}
$LockObject | ConvertTo-Json -Depth 3 | Set-Content -LiteralPath (Join-Path $Root "technicalwords.lock.json") -Encoding UTF8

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

Write-Host "Synced Technicalwords $Tag ($Version) from $Commit"

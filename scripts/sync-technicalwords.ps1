param(
  [string]$UpstreamPath,
  [switch]$Check,
  [switch]$CheckUpstream,
  [switch]$UseWorkingTree,
  [string]$Tag,
  [switch]$SyncCodexCache,
  [string]$CodexCachePath,
  [switch]$RebuildGhcpZip
)
$ErrorActionPreference = "Stop"
$VendorArgs = @("-B", (Join-Path $PSScriptRoot "vendor.py"), "technicalwords")
if ($UpstreamPath) { $VendorArgs += @("--upstream-path", $UpstreamPath) }
if ($Check) { $VendorArgs += "--check" }
if ($CheckUpstream) { $VendorArgs += "--check-upstream" }
if ($UseWorkingTree) { $VendorArgs += "--working-tree" }
if ($Tag) { $VendorArgs += @("--tag", $Tag) }
if ($SyncCodexCache) { $VendorArgs += "--sync-codex-cache" }
if ($CodexCachePath) { $VendorArgs += @("--codex-cache-path", $CodexCachePath) }
if ($RebuildGhcpZip) { $VendorArgs += "--rebuild-ghcp-zip" }
& python @VendorArgs
if ($LASTEXITCODE -ne 0) { throw "technicalwords vendor command failed with exit code $LASTEXITCODE" }

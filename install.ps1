<#
.SYNOPSIS
  One-click installer for sci-vector-illustrator Agent Skill & Zero-GenAI 3D Asset Vault.

.PARAMETER VaultDir
  Optional custom directory to copy the 16-item Zero-GenAI 3D Asset Vault to.
  If omitted, the skill automatically uses `<repo_root>/asset_vault` in place.

.PARAMETER WorkspaceDir
  Optional project workspace directory (e.g. "E:\反重力工作区") to also install `.agents\skills\sci-vector-illustrator`.
#>
param(
    [string]$VaultDir = "",
    [string]$WorkspaceDir = ""
)

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$SkillSrc = Join-Path $RepoRoot "skills\sci-vector-illustrator"
$VaultSrc = Join-Path $RepoRoot "asset_vault"

$Targets = @(
    (Join-Path $HOME ".gemini\config\skills\sci-vector-illustrator"),
    (Join-Path $HOME ".agents\skills\sci-vector-illustrator")
)
if ($WorkspaceDir -ne "") {
    $Targets += (Join-Path $WorkspaceDir ".agents\skills\sci-vector-illustrator")
}

$EffectiveVault = if ($VaultDir -ne "") { $VaultDir } else { $VaultSrc }
if ($VaultDir -ne "" -and ($VaultDir -ne $VaultSrc)) {
    New-Item -ItemType Directory -Path $VaultDir -Force | Out-Null
    Copy-Item -Path "$VaultSrc\*" -Destination $VaultDir -Recurse -Force
    Write-Host "[OK] Installed Zero-GenAI 3D Asset Vault -> $VaultDir" -ForegroundColor Green
}

foreach ($Dst in $Targets) {
    New-Item -ItemType Directory -Path $Dst -Force | Out-Null
    Copy-Item -Path "$SkillSrc\*" -Destination $Dst -Recurse -Force
    # Bundle asset_vault inside installed skill if no external SCI_VECTOR_VAULT is set
    $BundledVault = Join-Path $Dst "asset_vault"
    New-Item -ItemType Directory -Path $BundledVault -Force | Out-Null
    Copy-Item -Path "$EffectiveVault\*" -Destination $BundledVault -Recurse -Force
    Write-Host "[OK] Installed Skill + Vault -> $Dst" -ForegroundColor Green
}

Write-Host "`nInstallation complete! Restart or open a new agent session to use 'sci-vector-illustrator'." -ForegroundColor Cyan

# ==========================================================
# SMARTTECH - Nettoyage de la configuration Windows
# Auteur : Pape Souleye Gassama
# ==========================================================

$ErrorActionPreference = "Stop"

$ShareName = "Direction"
$Folder = "C:\SMARTTECH\Direction"
$GroupName = "SMARTTECH_Direction"
$UserName = "smarttech_smb"

Write-Host ""
Write-Host "=== NETTOYAGE SMARTTECH ===" -ForegroundColor Cyan

# 1. Verifier les privileges administrateur

$Identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$Principal = New-Object Security.Principal.WindowsPrincipal($Identity)

if (-not $Principal.IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)) {
    throw "Executez ce script en administrateur."
}

# 2. Supprimer uniquement le partage SMB du TP

$Share = Get-SmbShare -Name $ShareName -ErrorAction SilentlyContinue

if ($Share) {

    if ($Share.Path -ne $Folder) {
        throw "Le partage Direction pointe vers un autre dossier."
    }

    Remove-SmbShare -Name $ShareName -Force

    Write-Host "[OK] Partage Direction supprime"
}
else {
    Write-Host "[OK] Partage deja absent"
}

# 3. Restaurer les parametres SMB initiaux connus

Set-SmbServerConfiguration `
    -EnableSMB1Protocol $false `
    -RequireSecuritySignature $false `
    -Force | Out-Null

Write-Host "[OK] Configuration SMB restauree"

# 4. Supprimer les regles DNS NRPT du TP

$Rules = @(
    Get-DnsClientNrptRule |
    Where-Object { $_.Comment -eq "TP SMARTTECH" }
)

foreach ($Rule in $Rules) {

    Remove-DnsClientNrptRule `
        -Name $Rule.Name `
        -Force

    Write-Host "[OK] Regle NRPT supprimee"
}

Clear-DnsClientCache

# 5. Conserver les donnees

if (Test-Path $Folder) {
    Write-Host "[INFO] Dossier Direction conserve : $Folder"
}

# 6. Conserver les comptes pour eviter une suppression accidentelle

Write-Host "[INFO] Compte $UserName conserve"
Write-Host "[INFO] Groupe $GroupName conserve"

Write-Host ""
Write-Host "=== NETTOYAGE TERMINE ===" -ForegroundColor Green
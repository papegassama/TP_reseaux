# SMARTTECH - Remise en etat partielle de Windows
# Sans -Apply, aucune modification du partage, du DNS ou de SMB.

[CmdletBinding()]
param(
    [switch]$Apply,
    [switch]$RestoreSmbSignature
)

$ErrorActionPreference = 'Stop'
$folder = 'C:\SMARTTECH\Direction'
$namespaces = @('.glsi.lan', '.56.168.192.in-addr.arpa')

$identity = [Security.Principal.WindowsIdentity]::GetCurrent()
$principal = [Security.Principal.WindowsPrincipal]::new($identity)
if (-not $principal.IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)) {
    throw 'Ouvre PowerShell en administrateur.'
}

$shares = @(Get-SmbShare | Where-Object { $_.Name -eq 'Direction' })
if ($shares.Count -gt 1 -or
    ($shares.Count -eq 1 -and $shares[0].Path -ne $folder)) {
    throw 'Partage Direction ambigu ou chemin inattendu. Aucun changement.'
}

$rules = @(Get-DnsClientNrptRule | Where-Object {
    $ns = @($_.Namespace)
    $_.Comment -eq 'TP SMARTTECH' -and
    $ns.Count -gt 0 -and
    @($ns | Where-Object { $_ -notin $namespaces }).Count -eq 0
})

if ($Apply) { Write-Host '=== APPLICATION ===' }
else        { Write-Host '=== APERCU : aucun changement ===' }

if ($shares.Count -eq 1) {
    Write-Host "Retirer le partage SMB Direction : $folder"
} else {
    Write-Host 'Partage SMB Direction deja absent.'
}

foreach ($rule in $rules) {
    Write-Host "Retirer la regle NRPT : $($rule.Namespace -join ', ')"
}
if ($rules.Count -eq 0) { Write-Host 'Aucune regle NRPT ciblee trouvee.' }

if ($RestoreSmbSignature) {
    Write-Host 'Restaurer RequireSecuritySignature a False (serveur SMB entier).'
} else {
    Write-Host 'Configuration globale SMB conservee.'
}
Write-Host 'Dossier, fichiers, ACL NTFS, compte et groupe conserves.'

if (-not $Apply) { return }

if ($shares.Count -eq 1) {
    Remove-SmbShare -Name 'Direction' -ScopeName $shares[0].ScopeName -Force
}
foreach ($rule in $rules) {
    Remove-DnsClientNrptRule -Name $rule.Name -Force
}
if ($rules.Count -gt 0) { Clear-DnsClientCache }

if ($RestoreSmbSignature) {
    Set-SmbServerConfiguration -RequireSecuritySignature $false -Force
}

Write-Host '=== NETTOYAGE PARTIEL TERMINE ==='

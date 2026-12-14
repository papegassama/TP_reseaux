# ==========================================================
# SMARTTECH - Configuration du partage Windows Direction
# Domaine : glsi.lan
# Auteur : Pape Souleye Gassama
# ==========================================================

# Arreter le script en cas d'erreur
$ErrorActionPreference = "Stop"

# ----------------------------------------------------------
# CONFIGURATION
# ----------------------------------------------------------

$ShareName = "Direction"
$Folder = "C:\SMARTTECH\Direction"
$GroupName = "SMARTTECH_Direction"
$UserName = "smarttech_smb"

$BackupDir = "C:\SMARTTECH-SCRIPTS\backup"

Write-Host ""
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host "    CONFIGURATION SMARTTECH"
Write-Host "=====================================" -ForegroundColor Cyan

# ----------------------------------------------------------
# 1. VERIFIER LES PRIVILEGES ADMINISTRATEUR
# ----------------------------------------------------------

$Identity = [Security.Principal.WindowsIdentity]::GetCurrent()

$Principal = New-Object Security.Principal.WindowsPrincipal($Identity)

if (-not $Principal.IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator
)) {
    throw "Executez ce script en administrateur."
}

Write-Host "[OK] Privileges administrateur confirmes"

# ----------------------------------------------------------
# 2. VERIFIER LE DOSSIER DE SAUVEGARDE
# ----------------------------------------------------------

if (-not (Test-Path $BackupDir)) {

    New-Item `
        -ItemType Directory `
        -Path $BackupDir `
        -Force | Out-Null

    Write-Host "[OK] Dossier de sauvegarde cree"
}
else {
    Write-Host "[OK] Dossier de sauvegarde existant"
}

# ----------------------------------------------------------
# 3. CREER LE GROUPE LOCAL
# ----------------------------------------------------------

$Group = Get-LocalGroup `
    -Name $GroupName `
    -ErrorAction SilentlyContinue

if (-not $Group) {

    New-LocalGroup `
        -Name $GroupName `
        -Description "Groupe Direction SMARTTECH" |
        Out-Null

    Write-Host "[OK] Groupe cree : $GroupName"
}
else {
    Write-Host "[OK] Groupe deja existant : $GroupName"
}

# ----------------------------------------------------------
# 4. CREER L'UTILISATEUR LOCAL
# ----------------------------------------------------------

$User = Get-LocalUser `
    -Name $UserName `
    -ErrorAction SilentlyContinue

if (-not $User) {

    $Password = Read-Host `
        "Mot de passe pour $UserName" `
        -AsSecureString

    New-LocalUser `
        -Name $UserName `
        -Password $Password `
        -Description "Compte technique SMARTTECH" |
        Out-Null

    Write-Host "[OK] Utilisateur cree : $UserName"
}
else {
    Write-Host "[OK] Utilisateur deja existant : $UserName"
}

# ----------------------------------------------------------
# 5. AJOUTER L'UTILISATEUR AU GROUPE
# ----------------------------------------------------------

$UserSid = (Get-LocalUser -Name $UserName).SID.Value

$Members = @(
    Get-LocalGroupMember -Group $GroupName
)

$MemberExists = $false

foreach ($Member in $Members) {

    if ($Member.SID.Value -eq $UserSid) {
        $MemberExists = $true
        break
    }
}

if (-not $MemberExists) {

    Add-LocalGroupMember `
        -Group $GroupName `
        -Member $UserName

    Write-Host "[OK] Utilisateur ajoute au groupe"
}
else {
    Write-Host "[OK] Utilisateur deja membre du groupe"
}

# ----------------------------------------------------------
# 6. CREER OU CONSERVER LE DOSSIER DIRECTION
# ----------------------------------------------------------

if (-not (Test-Path $Folder)) {

    New-Item `
        -ItemType Directory `
        -Path $Folder `
        -Force |
        Out-Null

    Write-Host "[OK] Dossier cree : $Folder"
}
else {
    Write-Host "[OK] Dossier existant conserve"
}

# ----------------------------------------------------------
# 7. CONFIGURER LES PERMISSIONS NTFS
# ----------------------------------------------------------

Write-Host "[INFO] Verification des permissions NTFS"

# Ne pas modifier les ACL si elles correspondent deja
# aux permissions attendues.

$Acl = Get-Acl $Folder

$ExpectedGroup = "$env:COMPUTERNAME\$GroupName"

$HasGroupPermission = $false

foreach ($Access in $Acl.Access) {

    if (
        $Access.IdentityReference.Value -eq $ExpectedGroup -and
        $Access.FileSystemRights.ToString().Contains("Modify") -and
        $Access.AccessControlType -eq "Allow"
    ) {
        $HasGroupPermission = $true
    }
}

if (-not $HasGroupPermission) {

    & icacls.exe $Folder /grant "${GroupName}:(OI)(CI)M" |
        Out-Null

    if ($LASTEXITCODE -ne 0) {
        throw "Erreur lors de la configuration NTFS"
    }

    Write-Host "[OK] Permission NTFS SMARTTECH ajoutee"
}
else {
    Write-Host "[OK] Permission NTFS SMARTTECH deja presente"
}

# Conserver les autorisations existantes.
# Ne pas supprimer automatiquement les ACL du dossier.

# ----------------------------------------------------------
# 8. CREER OU VERIFIER LE PARTAGE SMB
# ----------------------------------------------------------

$Share = Get-SmbShare `
    -Name $ShareName `
    -ErrorAction SilentlyContinue

if (-not $Share) {

    New-SmbShare `
        -Name $ShareName `
        -Path $Folder `
        -ChangeAccess $GroupName `
        -FullAccess "BUILTIN\Administrators" `
        -EncryptData $true |
        Out-Null

    Write-Host "[OK] Partage SMB cree"
}
else {

    if ($Share.Path -ne $Folder) {
        throw "Le partage Direction existe avec un chemin different."
    }

    Set-SmbShare `
        -Name $ShareName `
        -EncryptData $true `
        -Force |
        Out-Null

    Write-Host "[OK] Partage existant conserve"
}

# ----------------------------------------------------------
# 9. VERIFIER LES DROITS DU PARTAGE SMB
# ----------------------------------------------------------

$ShareAccess = Get-SmbShareAccess -Name $ShareName

$ExpectedAccount = "$env:COMPUTERNAME\$GroupName"

$HasSharePermission = $false

foreach ($Access in $ShareAccess) {

    if (
        $Access.AccountName -eq $ExpectedAccount -and
        $Access.AccessRight -eq "Change" -and
        $Access.AccessControlType -eq "Allow"
    ) {
        $HasSharePermission = $true
    }
}

if (-not $HasSharePermission) {

    Grant-SmbShareAccess `
        -Name $ShareName `
        -AccountName $GroupName `
        -AccessRight Change `
        -Force |
        Out-Null

    Write-Host "[OK] Permission SMB SMARTTECH ajoutee"
}
else {
    Write-Host "[OK] Permission SMB SMARTTECH deja presente"
}

# ----------------------------------------------------------
# 10. CONFIGURER LA SECURITE SMB
# ----------------------------------------------------------

$SmbConfig = Get-SmbServerConfiguration

if (
    $SmbConfig.EnableSMB1Protocol -or
    -not $SmbConfig.RequireSecuritySignature
) {

    Set-SmbServerConfiguration `
        -EnableSMB1Protocol $false `
        -RequireSecuritySignature $true `
        -Force |
        Out-Null

    Write-Host "[OK] Securite SMB configuree"
}
else {
    Write-Host "[OK] Securite SMB deja conforme"
}

# ----------------------------------------------------------
# 11. VERIFICATION FINALE
# ----------------------------------------------------------

Write-Host ""
Write-Host "=== PARTAGE WINDOWS ===" -ForegroundColor Cyan

Get-SmbShare -Name $ShareName |
    Select-Object Name, Path, EncryptData

Write-Host ""
Write-Host "=== AUTORISATIONS SMB ===" -ForegroundColor Cyan

Get-SmbShareAccess -Name $ShareName

Write-Host ""
Write-Host "=== CONFIGURATION SMB ===" -ForegroundColor Cyan

Get-SmbServerConfiguration |
    Select-Object `
        EnableSMB1Protocol,
        EnableSMB2Protocol,
        RequireSecuritySignature

Write-Host ""
Write-Host "=====================================" -ForegroundColor Green
Write-Host " CONFIGURATION SMARTTECH TERMINEE"
Write-Host "=====================================" -ForegroundColor Green
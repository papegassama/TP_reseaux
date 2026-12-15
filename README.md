# SMARTTECH - Infrastructure réseau automatisée

**Auteur :** Pape Souleye Gassama  
**Formation :** L3 GLSI  
**Domaine :** glsi.lan

## 1. Présentation du projet

SMARTTECH est une PME fictive disposant d'une infrastructure
réseau intégrant des services Linux et Windows.

Ce TP a pour objectif de déployer, sécuriser et automatiser
les services réseau, la gestion des utilisateurs et les
autorisations d'accès.

## 2. Architecture réseau

| Machine | Adresse IP | Rôle |
|---------|------------|------|
| Kratos | 192.168.56.10 | Serveur Linux |
| Spirit | 192.168.56.50 | Client Linux |
| PC-WIN | 192.168.56.1 | Poste Windows |

Kratos possède deux interfaces :

- enp0s3 : réseau en pont, accès Internet.
- enp0s8 : réseau privé hôte seul.

## 3. Services déployés

### DHCP - Kea
- Réservation DHCP pour Spirit.
- Adresse attribuée : 192.168.56.50.
- DNS distribué : 192.168.56.10.
- Domaine distribué : glsi.lan.

### DNS - BIND9
- Zone directe : glsi.lan.
- Zone inverse : 56.168.192.in-addr.arpa.
- Alias : fichiers.glsi.lan et bureau.glsi.lan.

### SSH
- Authentification par clés ED25519.
- Authentification par mot de passe désactivée.
- Connexion directe root interdite.

### Accès graphique
- XRDP : bureau.glsi.lan:3389.
- noVNC : bureau.glsi.lan:6080.
- Environnement graphique : XFCE.

### Samba
Trois partages sont configurés :

- projets
- direction
- homes

Le partage direction impose le chiffrement SMB3.

## 4. Matrice des droits

| Utilisateur | Projets | Direction | Home |
|-------------|---------|-----------|------|
| bouki | RW | Refusé | Personnel |
| toto | Lecture | Refusé | Personnel |
| dg | RW | RW | Personnel |

La matrice est définie dans :

`spec/matrice-droits.yaml`

## 5. Automatisation

### Provisionnement Linux

Le script suivant crée et configure les utilisateurs,
les groupes, les comptes Samba et les ACL :

```bash
sudo python3 scripts/provision.py
```

### Configuration Windows

```powershell
.\setup-share.ps1
```

Le script configure le partage Windows Direction.

### Nettoyage Windows

```powershell
.\cleanup.ps1
```

Attention : le nettoyage actuel est conservateur.
Il ne restaure pas encore intégralement les comptes
et les autorisations NTFS initiales.

## 6. Tests automatisés

Depuis Spirit :

```bash
python3 ~/smarttech-tests/run-tests.py
```

Les tests couvrent notamment :

- DHCP et DNS.
- Résolution DNS directe et inverse.
- SSH par clé.
- Ports réseau.
- Lecture et écriture Samba.
- Refus des accès non autorisés.
- Isolation des dossiers personnels.
- Refus des connexions invitées.

Un résultat de 63 tests réussis a été conservé dans :

`resultats-63-pass.txt`

## 7. Sécurité

- SMB3 minimum.
- Signature SMB obligatoire.
- Chiffrement SMB3 exigé sur direction.
- Aucun accès invité aux partages SMARTTECH.
- Samba limité au réseau privé.
- Secrets exclus du dépôt Git.

Le chiffrement SMB3 a été confirmé avec TShark :

- SMB2 Transform Header.
- ProtocolId : 0xfd534d42.
- Encrypted : True.

## 8. Organisation du dépôt

- config/ : configurations des services.
- spec/ : matrice YAML.
- scripts/ : scripts Python, Bash et PowerShell.
- resultats-63-pass.txt : résultats des tests.

## 9. Limites et améliorations

- Finaliser la restauration complète de Windows.
- Renforcer la révocation des droits sur les fichiers existants.
- Finaliser le test automatique du chiffrement SMB3.
- Sécuriser l'accès web noVNC avec HTTPS/WSS.

## 10. Démonstration

La démonstration de 15 minutes présente :

1. L'architecture réseau.
2. Les services DHCP et DNS.
3. SSH, RDP et noVNC.
4. La matrice YAML et le provisionnement.
5. Les droits Samba.
6. Les tests automatisés.
7. La preuve du chiffrement SMB3.

## Auteur

Pape Souleye Gassama  
L3 GLSI

#!/usr/bin/env python3


import os
import pwd
import grp
import yaml
import subprocess
import getpass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MATRICE = BASE_DIR / "spec" / "matrice-droits.yaml"


def executer(commande):
    print(f"[EXEC] {' '.join(commande)}")
    subprocess.run(commande, check=True)


def charger_matrice():
    with open(MATRICE, "r", encoding="utf-8") as fichier:
        return yaml.safe_load(fichier)


def creer_groupes(groupes):
    for nom in groupes:
        try:
            grp.getgrnam(nom)
            print(f"[OK] Groupe {nom} existe déjà")
        except KeyError:
            executer(["groupadd", nom])
            print(f"[OK] Groupe {nom} créé")


def creer_utilisateurs(utilisateurs):
    for utilisateur in utilisateurs:

        nom = utilisateur["nom"]
        groupes = utilisateur["groupes"]

        try:
            pwd.getpwnam(nom)
            print(f"[OK] Utilisateur {nom} existe déjà")

        except KeyError:
            executer(["useradd", "-m", "-s", "/bin/bash", nom])
            print(f"[OK] Utilisateur {nom} créé")

        executer(["usermod", "-aG", ",".join(groupes), nom])


def creer_dossiers(partages):
    for partage in partages:
        nom = partage["nom"]

        if nom == "homes":
            continue

        chemin = Path(partage["chemin"])

        chemin.mkdir(parents=True, exist_ok=True)

        executer(["chmod", "700", str(chemin)])

        print(f"[OK] Dossier {nom} prêt : {chemin}")


def appliquer_acl(partages, utilisateurs):
    for partage in partages:

        if partage["nom"] == "homes":
            continue

        chemin = partage["chemin"]

        # Utilisateurs geres par notre matrice
        utilisateurs_geres = [u["nom"] for u in utilisateurs]

        # Supprimer leurs anciennes ACL sur le dossier
        for utilisateur in utilisateurs_geres:
            executer([
                "setfacl", "-x",
                f"u:{utilisateur}",
                chemin
            ])

            executer([
                "setfacl", "-d", "-x",
                f"u:{utilisateur}",
                chemin
            ])

        # Appliquer les droits declares dans le YAML
        for acces in partage["acces"]:

            utilisateur = acces["utilisateur"]
            droit = acces["droit"]

            if droit == "rw":
                permissions = "rwx"

            elif droit == "r":
                permissions = "r-x"

            else:
                raise ValueError(f"Droit inconnu : {droit}")

            executer([
                "setfacl", "-m",
                f"u:{utilisateur}:{permissions}",
                chemin
            ])

            executer([
                "setfacl", "-d", "-m",
                f"u:{utilisateur}:{permissions}",
                chemin
            ])

            print(
                f"[OK] ACL {utilisateur} : "
                f"{permissions} sur {chemin}"
            )


def creer_comptes_samba(utilisateurs):
    for utilisateur in utilisateurs:
        nom = utilisateur["nom"]

        resultat = subprocess.run(
            ["pdbedit", "-L"],
            capture_output=True,
            text=True,
            check=True
        )

        comptes = {
            ligne.split(":")[0]
            for ligne in resultat.stdout.splitlines()
            if ligne.strip()
        }

        if nom in comptes:
            print(f"[OK] Compte Samba {nom} existe déjà")
            continue

        print(f"[INFO] Création du compte Samba : {nom}")

        mot_de_passe = getpass.getpass(
            f"Mot de passe Samba pour {nom} : "
        )

        confirmation = getpass.getpass(
            "Confirmer le mot de passe : "
        )

        if mot_de_passe != confirmation:
            raise ValueError(
                f"Les mots de passe ne correspondent pas pour {nom}"
            )

        if not mot_de_passe:
            raise ValueError("Le mot de passe ne peut pas être vide")

        subprocess.run(
            ["smbpasswd", "-s", "-a", nom],
            input=f"{mot_de_passe}\n{mot_de_passe}\n",
            text=True,
            check=True,
            capture_output=True
        )

        print(f"[OK] Compte Samba {nom} créé")


def synchroniser_samba(partages):
    import re

    smb_conf = Path("/etc/samba/smb.conf")
    original = smb_conf.read_text()
    contenu = original

    for partage in partages:
        nom = partage["nom"]

        if nom == "homes":
            continue

        acces = partage.get("acces", [])

        autorises = [
            a["utilisateur"] for a in acces
        ]

        ecriture = [
            a["utilisateur"]
            for a in acces
            if a["droit"] == "rw"
        ]

        motif = (
            r"(?ims)^\\[" + re.escape(nom)
            + r"\\]\\s*.*?(?=^\\[|\\Z)"
        )

        correspondance = re.search(motif, contenu)

        if not correspondance:
            raise ValueError(
                f"Section Samba introuvable : {nom}"
            )

        section = correspondance.group(0)

        section = re.sub(
            r"(?im)^\\s*valid users\\s*=.*$",
            "    valid users = " + " ".join(autorises),
            section
        )

        section = re.sub(
            r"(?im)^\\s*write list\\s*=.*$",
            "    write list = " + " ".join(ecriture),
            section
        )

        contenu = (
            contenu[:correspondance.start()]
            + section
            + contenu[correspondance.end():]
        )

    if contenu != original:
        smb_conf.write_text(contenu)

        subprocess.run(
            ["testparm", "-s"],
            check=True,
            stdout=subprocess.DEVNULL
        )

        subprocess.run(
            ["systemctl", "reload", "smbd"],
            check=True
        )

        print("[OK] Samba synchronise depuis le YAML")
    else:
        print("[OK] Samba deja conforme au YAML")

def main():

    if os.geteuid() != 0:
        print("[ERREUR] Exécutez ce script avec sudo")
        return

    print("=== PROVISIONNEMENT SMARTTECH ===")

    matrice = charger_matrice()

    creer_groupes(matrice["groupes"])
    creer_utilisateurs(matrice["utilisateurs"])
    creer_comptes_samba(matrice["utilisateurs"])
    creer_dossiers(matrice["partages"])
    appliquer_acl(
        matrice["partages"],
        matrice["utilisateurs"]
    )

    print("=== PROVISIONNEMENT TERMINÉ ===")


if __name__ == "__main__":
    main()

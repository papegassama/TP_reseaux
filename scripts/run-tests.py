#!/usr/bin/env python3

import subprocess
import socket
import sys
from pathlib import Path
import uuid
import tempfile
import yaml


RESEAU = {
    "ip": "192.168.56.50",
    "dns": "192.168.56.10",
    "domaine": "glsi.lan"
}

NOMS_DNS = {
    "srv.glsi.lan": "192.168.56.10",
    "pc-win.glsi.lan": "192.168.56.1",
    "cli-linux.glsi.lan": "192.168.56.50",
    "bureau.glsi.lan": "192.168.56.10",
    "fichiers.glsi.lan": "192.168.56.10"
}

reussis = 0
echoues = 0


def executer(commande):
    return subprocess.run(
        commande,
        capture_output=True,
        text=True,
        timeout=10
    )


def resultat(nom, succes, details=""):
    global reussis, echoues

    if succes:
        reussis += 1
        print(f"[PASS] {nom}")
    else:
        echoues += 1
        print(f"[FAIL] {nom} : {details}")


def tester_reseau():
    print("\n=== TESTS RESEAU ===")

    ip = executer([
        "ip", "-4", "-o", "addr", "show", "enp0s3"
    ])

    resultat(
        "Adresse IP DHCP",
        RESEAU["ip"] in ip.stdout,
        ip.stdout.strip()
    )

    nmcli = executer([
        "nmcli",
        "-g",
        "IP4.DNS,IP4.DOMAIN",
        "device",
        "show",
        "enp0s3"
    ])

    resultat(
        "DNS et domaine DHCP",
        RESEAU["dns"] in nmcli.stdout
        and RESEAU["domaine"] in nmcli.stdout,
        nmcli.stdout.strip()
    )


def tester_dns():
    print("\n=== TESTS DNS ===")

    for nom, ip_attendue in NOMS_DNS.items():

        try:
            ip_obtenue = socket.gethostbyname(nom)

            resultat(
                f"DNS {nom}",
                ip_obtenue == ip_attendue,
                f"obtenu={ip_obtenue}"
            )

        except socket.gaierror as erreur:
            resultat(
                f"DNS {nom}",
                False,
                str(erreur)
            )


def tester_ssh():
    print("\n=== TEST SSH ===")

    commande = [
        "ssh",
        "-i", "/home/psg/.ssh/id_ed25519_tp",
        "-o", "BatchMode=yes",
        "-o", "IdentitiesOnly=yes",
        "-o", "PasswordAuthentication=no",
        "-o", "ConnectTimeout=5",
        "falla@srv.glsi.lan",
        "whoami"
    ]

    try:
        resultat_ssh = executer(commande)

        resultat(
            "Connexion SSH par cle",
            resultat_ssh.returncode == 0
            and resultat_ssh.stdout.strip() == "falla",
            resultat_ssh.stderr.strip()
        )

    except subprocess.TimeoutExpired:
        resultat("Connexion SSH par cle", False, "Timeout")


def tester_ports():
    print("\n=== TESTS DES PORTS ===")

    ports = {
        "SSH": ("srv.glsi.lan", 22),
        "DNS TCP": ("srv.glsi.lan", 53),
        "SMB Kratos": ("srv.glsi.lan", 445),
        "RDP": ("bureau.glsi.lan", 3389),
        "noVNC": ("bureau.glsi.lan", 6080),
        "SMB Windows": ("pc-win.glsi.lan", 445)
    }

    for nom, (hote, port) in ports.items():
        try:
            with socket.create_connection((hote, port), timeout=3):
                resultat(f"Port {nom} ({port})", True)

        except (OSError, socket.timeout) as erreur:
            resultat(f"Port {nom} ({port})", False, str(erreur))


def commande_samba(utilisateur, partage, commande):
    auth = (
        Path.home()
        / ".smarttech-secrets"
        / f"{utilisateur}.auth"
    )

    if not auth.is_file():
        raise FileNotFoundError(
            f"Identifiants absents pour {utilisateur}"
        )

    return subprocess.run(
        [
            "smbclient",
            f"//srv.glsi.lan/{partage}",
            "-A", str(auth),
            "-m", "SMB3",
            "-E",
            "-c", commande
        ],
        capture_output=True,
        text=True,
        timeout=20
    )


def tester_lectures_samba():
    print("\n=== TESTS SAMBA : LECTURE ===")

    matrice_path = (
        Path.home()
        / "smarttech-tests"
        / "spec"
        / "matrice-droits.yaml"
    )

    with open(matrice_path, encoding="utf-8") as fichier:
        matrice = yaml.safe_load(fichier)

    for partage in matrice["partages"]:

        nom_partage = partage["nom"]

        if nom_partage == "homes":
            continue

        for acces in partage.get("acces", []):

            utilisateur = acces["utilisateur"]

            try:
                reponse = commande_samba(
                    utilisateur,
                    nom_partage,
                    "ls"
                )

                succes = (
                    reponse.returncode == 0
                    and "NT_STATUS" not in (
                        reponse.stdout + reponse.stderr
                    )
                )

                resultat(
                    f"Lecture {utilisateur}/{nom_partage}",
                    succes,
                    reponse.stderr.strip()
                )

            except (OSError, subprocess.TimeoutExpired) as erreur:
                resultat(
                    f"Lecture {utilisateur}/{nom_partage}",
                    False,
                    str(erreur)
                )

def tester_ecritures_samba():
    print("\n=== TESTS SAMBA : ECRITURE ===")

    matrice_path = (
        Path.home()
        / "smarttech-tests"
        / "spec"
        / "matrice-droits.yaml"
    )

    with open(matrice_path, encoding="utf-8") as fichier:
        matrice = yaml.safe_load(fichier)

    for partage in matrice["partages"]:

        nom_partage = partage["nom"]

        if nom_partage == "homes":
            continue

        for acces in partage.get("acces", []):

            utilisateur = acces["utilisateur"]
            droit = acces["droit"]

            nom_fichier = f"smarttech-test-{uuid.uuid4().hex}.txt"

            with tempfile.TemporaryDirectory() as dossier:
                fichier_local = Path(dossier) / nom_fichier
                fichier_local.write_text(
                    "Test automatique SMARTTECH",
                    encoding="utf-8"
                )

                try:
                    reponse = commande_samba(
                        utilisateur,
                        nom_partage,
                        f'put "{fichier_local}" "{nom_fichier}"'
                    )

                    sortie = reponse.stdout + reponse.stderr

                    ecriture_reussie = (
                        reponse.returncode == 0
                        and "NT_STATUS" not in sortie
                        and "Error" not in sortie
                    )

                    attendu = droit == "rw"

                    resultat(
                        f"Ecriture {utilisateur}/{nom_partage}",
                        ecriture_reussie == attendu,
                        f"attendu={attendu}, obtenu={ecriture_reussie}"
                    )

                    # Nettoyer uniquement les fichiers
                    # effectivement crees par ce test.
                    if ecriture_reussie:
                        commande_samba(
                            utilisateur,
                            nom_partage,
                            f'del "{nom_fichier}"'
                        )

                except (
                    OSError,
                    subprocess.TimeoutExpired
                ) as erreur:

                    resultat(
                        f"Ecriture {utilisateur}/{nom_partage}",
                        False,
                        str(erreur)
                    )


def tester_refus_samba():
    print("\n=== TESTS SAMBA : ACCES INTERDITS ===")

    matrice_path = (
        Path.home()
        / "smarttech-tests"
        / "spec"
        / "matrice-droits.yaml"
    )

    with open(matrice_path, encoding="utf-8") as fichier:
        matrice = yaml.safe_load(fichier)

    utilisateurs = [
        u["nom"] for u in matrice["utilisateurs"]
    ]

    for partage in matrice["partages"]:

        nom_partage = partage["nom"]

        if nom_partage == "homes":
            continue

        autorises = {
            acces["utilisateur"]
            for acces in partage.get("acces", [])
        }

        for utilisateur in utilisateurs:

            if utilisateur in autorises:
                continue

            try:
                reponse = commande_samba(
                    utilisateur,
                    nom_partage,
                    "ls"
                )

                sortie = reponse.stdout + reponse.stderr

                refus = (
                    reponse.returncode != 0
                    and (
                        "NT_STATUS_ACCESS_DENIED" in sortie
                        or "NT_STATUS_BAD_NETWORK_NAME" in sortie
                    )
                )

                resultat(
                    f"Refus {utilisateur}/{nom_partage}",
                    refus,
                    sortie.strip()[-200:]
                )

            except (
                OSError,
                subprocess.TimeoutExpired
            ) as erreur:

                resultat(
                    f"Refus {utilisateur}/{nom_partage}",
                    False,
                    str(erreur)
                )


def tester_invites():
    print("\n=== TESTS ACCES INVITES ===")

    for partage in ["projets", "direction"]:

        commande = [
            "smbclient",
            f"//srv.glsi.lan/{partage}",
            "-U", "%",
            "-N",
            "-m", "SMB3",
            "-c", "ls"
        ]

        try:
            reponse = subprocess.run(
                commande,
                capture_output=True,
                text=True,
                timeout=15
            )

            sortie = reponse.stdout + reponse.stderr

            refus = (
                reponse.returncode != 0
                and "NT_STATUS_ACCESS_DENIED" in sortie
            )

            resultat(
                f"Invite refuse sur {partage}",
                refus,
                sortie.strip()[-200:] if not refus else ""
            )

        except (OSError, subprocess.TimeoutExpired) as erreur:
            resultat(
                f"Invite refuse sur {partage}",
                False,
                str(erreur)
            )


def tester_homes():
    print("\n=== TESTS SAMBA : HOMES ===")

    matrice_path = (
        Path.home()
        / "smarttech-tests"
        / "spec"
        / "matrice-droits.yaml"
    )

    with open(matrice_path, encoding="utf-8") as fichier:
        matrice = yaml.safe_load(fichier)

    utilisateurs = [
        u["nom"] for u in matrice["utilisateurs"]
    ]

    for utilisateur in utilisateurs:

        # Test 1 : acces a son propre dossier
        try:
            reponse = commande_samba(
                utilisateur,
                utilisateur,
                "ls"
            )

            sortie = reponse.stdout + reponse.stderr

            succes = (
                reponse.returncode == 0
                and "NT_STATUS" not in sortie
            )

            resultat(
                f"Home personnel {utilisateur}",
                succes,
                sortie.strip()[-200:] if not succes else ""
            )

        except (OSError, subprocess.TimeoutExpired) as erreur:
            resultat(
                f"Home personnel {utilisateur}",
                False,
                str(erreur)
            )

        # Test 2 : acces aux dossiers des autres
        for autre in utilisateurs:

            if autre == utilisateur:
                continue

            try:
                reponse = commande_samba(
                    utilisateur,
                    autre,
                    "ls"
                )

                sortie = reponse.stdout + reponse.stderr

                refus = (
                    reponse.returncode != 0
                    and "NT_STATUS_ACCESS_DENIED" in sortie
                )

                resultat(
                    f"Isolation {utilisateur} vers {autre}",
                    refus,
                    sortie.strip()[-200:] if not refus else ""
                )

            except (OSError, subprocess.TimeoutExpired) as erreur:
                resultat(
                    f"Isolation {utilisateur} vers {autre}",
                    False,
                    str(erreur)
                )


def tester_ecriture_homes():
    print("\n=== TESTS HOMES : ECRITURE ===")

    matrice_path = (
        Path.home()
        / "smarttech-tests"
        / "spec"
        / "matrice-droits.yaml"
    )

    with open(matrice_path, encoding="utf-8") as fichier:
        matrice = yaml.safe_load(fichier)

    utilisateurs = [
        u["nom"] for u in matrice["utilisateurs"]
    ]

    for utilisateur in utilisateurs:

        nom_fichier = (
            f"smarttech-home-{uuid.uuid4().hex}.txt"
        )

        with tempfile.TemporaryDirectory() as dossier:

            fichier_local = Path(dossier) / nom_fichier

            fichier_local.write_text(
                "Test automatique HOME SMARTTECH",
                encoding="utf-8"
            )

            try:
                reponse = commande_samba(
                    utilisateur,
                    utilisateur,
                    f'put "{fichier_local}" "{nom_fichier}"'
                )

                sortie = reponse.stdout + reponse.stderr

                ecriture_reussie = (
                    reponse.returncode == 0
                    and "NT_STATUS" not in sortie
                    and "Error" not in sortie
                )

                resultat(
                    f"Ecriture home {utilisateur}",
                    ecriture_reussie,
                    sortie.strip()[-200:]
                    if not ecriture_reussie else ""
                )

                if ecriture_reussie:
                    nettoyage = commande_samba(
                        utilisateur,
                        utilisateur,
                        f'del "{nom_fichier}"'
                    )

                    resultat(
                        f"Nettoyage home {utilisateur}",
                        nettoyage.returncode == 0,
                        nettoyage.stderr.strip()
                    )

            except (OSError, subprocess.TimeoutExpired) as erreur:
                resultat(
                    f"Ecriture home {utilisateur}",
                    False,
                    str(erreur)
                )

def tester_dns_inverse():
    print("\n=== TESTS DNS INVERSES ===")

    correspondances = {
        "192.168.56.10": "srv.glsi.lan",
        "192.168.56.1": "pc-win.glsi.lan",
        "192.168.56.50": "cli-linux.glsi.lan"
    }

    for adresse, nom_attendu in correspondances.items():

        try:
            nom_obtenu = socket.gethostbyaddr(adresse)[0]

            resultat(
                f"DNS inverse {adresse}",
                nom_obtenu.rstrip(".") == nom_attendu,
                f"obtenu={nom_obtenu}"
            )

        except (socket.herror, socket.gaierror) as erreur:
            resultat(
                f"DNS inverse {adresse}",
                False,
                str(erreur)
            )

def tester_bail_dhcp():
    print("\n=== TEST DU BAIL DHCP KEA ===")

    try:
        profil = subprocess.run(
            [
                "nmcli", "-g", "ipv4.method",
                "connection", "show", "Wired connection 1"
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

        options = subprocess.run(
            [
                "nmcli", "-g", "DHCP4.OPTION",
                "device", "show", "enp0s3"
            ],
            capture_output=True,
            text=True,
            timeout=10
        )

        valeurs = {}

        for element in options.stdout.split("|"):
            if "=" in element:
                cle, valeur = element.split("=", 1)
                valeurs[cle.strip()] = valeur.strip()

        attendu = {
            "dhcp_server_identifier": "192.168.56.10",
            "ip_address": "192.168.56.50",
            "domain_name_servers": "192.168.56.10",
            "domain_name": "glsi.lan"
        }

        resultat(
            "Attribution IPv4 automatique",
            profil.returncode == 0
            and profil.stdout.strip() == "auto"
        )

        for cle, valeur_attendue in attendu.items():
            valeur_obtenue = valeurs.get(cle)

            resultat(
                f"DHCP {cle}",
                options.returncode == 0
                and valeur_obtenue == valeur_attendue,
                f"attendu={valeur_attendue}, obtenu={valeur_obtenue}"
            )

    except (OSError, subprocess.TimeoutExpired) as erreur:
        resultat("Verification bail DHCP", False, str(erreur))



def synchroniser_matrice():
    print("\n=== SYNCHRONISATION YAML ===")

    source = (
        "falla@srv.glsi.lan:"
        "/home/falla/tp-smarttech/spec/matrice-droits.yaml"
    )

    destination = str(
        Path.home() / "smarttech-tests/spec/matrice-droits.yaml"
    )

    commande = [
        "scp",
        "-i", str(Path.home() / ".ssh/id_ed25519_tp"),
        "-o", "BatchMode=yes",
        "-o", "IdentitiesOnly=yes",
        "-o", "ConnectTimeout=5",
        source,
        destination
    ]

    reponse = subprocess.run(
        commande,
        capture_output=True,
        text=True,
        timeout=15
    )

    if reponse.returncode != 0:
        raise RuntimeError(
            "Impossible de synchroniser la matrice : "
            + reponse.stderr.strip()
        )

    with open(destination, encoding="utf-8") as fichier_yaml:
        matrice = yaml.safe_load(fichier_yaml)

    if not isinstance(matrice, dict):
        raise ValueError("Matrice YAML invalide")

    resultat("Synchronisation matrice YAML", True)

def main():
    print("====================================")
    print("       TESTS SMARTTECH")
    print("====================================")

    synchroniser_matrice()
    tester_reseau()
    tester_dns()
    tester_ssh()
    tester_ports()
    tester_lectures_samba()
    tester_ecritures_samba()
    tester_refus_samba()
    tester_invites()
    tester_homes()
    tester_ecriture_homes()
    tester_chiffrement_smb()
    tester_dns_inverse()
    tester_bail_dhcp()

    print("\n====================================")
    print(f"PASS : {reussis}")
    print(f"FAIL : {echoues}")
    print("====================================")

    sys.exit(0 if echoues == 0 else 1)




def tester_chiffrement_smb():
    print("\n=== TEST CHIFFREMENT SMB3 ===")

    import time

    ssh = [
        "ssh",
        "-i", str(Path.home() / ".ssh/id_ed25519_tp"),
        "-o", "BatchMode=yes",
        "-o", "IdentitiesOnly=yes",
        "-o", "ConnectTimeout=5",
        "falla@srv.glsi.lan"
    ]

    script = "/usr/local/sbin/smarttech-capture.sh"

    capture = None

    try:
        capture = subprocess.Popen(
            ssh + [f"sudo -n {script} capture"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        time.sleep(3)

        if capture.poll() is not None:
            resultat(
                "Chiffrement SMB3 Direction",
                False,
                "Capture terminee prematurement"
            )
            return

        smb = commande_samba("dg", "direction", "ls")

        stdout, stderr = capture.communicate(timeout=30)

        capture_ok = (
            capture.returncode == 0
            and "[OK] Capture enregistree" in stdout
        )

        smb_ok = (
            smb.returncode == 0
            and "NT_STATUS" not in (smb.stdout + smb.stderr)
        )

        if not capture_ok or not smb_ok:
            resultat(
                "Chiffrement SMB3 Direction",
                False,
                f"Capture={capture.returncode}, SMB={smb.returncode}"
            )
            return

        analyse = subprocess.run(
            ssh + [f"sudo -n {script} analyse"],
            capture_output=True,
            text=True,
            timeout=20
        )

        sortie = analyse.stdout

        succes = (
            analyse.returncode == 0
            and "SMB2 Transform Header" in sortie
            and "Encrypted: True" in sortie
        )

        resultat(
            "Chiffrement SMB3 Direction",
            succes,
            sortie[-300:] if not succes else ""
        )

    except (OSError, subprocess.TimeoutExpired) as erreur:
        if capture is not None and capture.poll() is None:
            capture.kill()
            capture.communicate()

        resultat(
            "Chiffrement SMB3 Direction",
            False,
            str(erreur)
        )


if __name__ == "__main__":
    main()

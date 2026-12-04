# Rapports de travaux pratiques

Compilation des rapports fournis au format Markdown.

# Rapport TP RDP

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_469f56bdc3220f61ed7381b845e329f964add8fb.png>)

TP RDP :

Configuration et utilisation de RDP

Services Réseaux Avancés – L3 GLSI

3/12/2026

Réalisé par :

Pape Souleye Gassama

Sommaire

Introduction 3

1. Activation du Bureau à distance sur le serveur Windows 3

2. Autorisation des utilisateurs 4

3. Connexion depuis un client Windows 5

4. Connexion depuis un client Linux avec Remmina 6

5. Connexion enregistrée dans Remmina 7

6. Activation du service RDP sous VirtualBox 8

Conclusion 8

## Introduction

Ce TP a pour objectif de configurer et d’utiliser le protocole RDP (Remote Desktop Protocol) afin d’accéder à un ordinateur Windows à distance de manière sécurisée. RDP utilise le port TCP 3389 et permet d’obtenir le bureau complet de la machine distante. Nous avons activé le Bureau à distance sur un serveur Windows, autorisé un utilisateur, puis testé la connexion depuis un client Windows et depuis un client Linux (Remmina). Enfin, nous avons activé le serveur RDP intégré à VirtualBox pour accéder à une machine virtuelle.

## 1. Activation du Bureau à distance sur le serveur Windows

Sur la machine serveur Windows, nous avons ouvert les paramètres du Bureau à distance et basculé l’option Bureau à distance sur On. La page affiche aussi le nom du PC (Kratos), qui peut servir à se connecter à la place de l’adresse IP. L’adresse IP notée pour ce serveur est 192.168.1.4.

Chemin :

Paramètres > Système > Bureau à distance

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_e77ebde2fbb892c8c9ae9ef51dcb207390d8f0b2.png>)

Capture 1 : Bureau à distance activé et nom du PC (Kratos)

## 2. Autorisation des utilisateurs

Par défaut, seuls les administrateurs peuvent se connecter en RDP. Nous avons ouvert Utilisateurs du Bureau à distance pour vérifier qui est autorisé : le compte fallf8644@gmail.com figure dans la liste et la fenêtre précise qu’il a déjà accès. Le bouton Ajouter permet d’autoriser d’autres comptes.

Chemin :

Bureau à distance > Utilisateurs du Bureau à distance > Ajouter

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_60a17419ab195825760ed8955211e663b861e9d9.png>)

Capture 2 : Liste des utilisateurs autorisés à se connecter en RDP

## 3. Connexion depuis un client Windows

Depuis le client Windows, nous avons lancé l’outil Connexion Bureau à distance, renseigné l’adresse du serveur puis saisi les identifiants d’un compte autorisé. La connexion utilise le port 3389 : on le voit dans la barre de titre de la fenêtre (10.7.6.106:3389). Le bureau distant s’affiche alors avec le compte fallf8644@gmail.com : nous contrôlons le serveur comme si nous étions devant.

Commande :

mstsc

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_784021d4b9be2067c2d98fd0439c8748a29adf8f.png>)

Capture 3 : Session Bureau à distance ouverte depuis le client Windows

## 4. Connexion depuis un client Linux avec Remmina

Sur Ubuntu, nous utilisons le client Remmina avec son plugin RDP. Nous avons choisi le protocole RDP et indiqué l’adresse du serveur Windows. À la première connexion, Remmina affiche les détails du certificat du serveur (sujet et émetteur CN = Kratos, avec son empreinte) : nous devons l’accepter en cliquant sur Yes pour poursuivre.

Commandes :

sudo apt update

sudo apt install remmina remmina-plugin-rdp

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_34fb307637c3bd881f1ba2e8ad29b72742fc9aaf.png>)

Capture 4 : Demande d’acceptation du certificat du serveur dans Remmina

## 5. Connexion enregistrée dans Remmina

Une fois la connexion établie, elle est enregistrée dans la liste de Remmina sous le nom Quick Connect, avec le plugin RDP et le serveur 192.168.1.5. La colonne Last used indique la date de dernière utilisation (2026-12-03 – 14:55:19), ce qui atteste que la connexion a bien été lancée depuis cette machine.

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_cc506786ae082a26f73f89771ace67665339cf87.png>)

Capture 5 : Connexion RDP enregistrée dans Remmina

## 6. Activation du service RDP sous VirtualBox

VirtualBox peut offrir un accès distant à une machine virtuelle via RDP. Dans les paramètres de la VM, rubrique Display > Remote Display, nous avons coché Enable Server avec le port 3389, la méthode de sécurité RDP, la méthode d’authentification Null et un délai d’authentification de 5000 ms. Après avoir démarré la machine, on s’y connecte avec n’importe quel client RDP en utilisant l’adresse IP de la machine physique.

Paramètres :

Display > Remote Display

Enable Server : activé

Server Port : 3389

Security Method : RDP

Authentication Method : Null

Authentication Timeout : 5000

![Image extraite du rapport Rapport TP RDP](<Rapports_TP_media/Rapport TP RDP_final_ad141bf014b510ef2ed8d5e35a9af0b8bfdf0054.png>)

Capture 6 : Serveur de bureau à distance activé dans VirtualBox

## Conclusion

Ce TP nous a permis d’activer le Bureau à distance sur un serveur Windows, d’autoriser un utilisateur et d’accéder au serveur depuis un client Windows puis un client Linux (Remmina) grâce au protocole RDP sur le port 3389. Nous avons aussi vu comment activer le serveur RDP de VirtualBox pour accéder à une machine virtuelle. RDP offre ainsi une administration à distance pratique, à condition de limiter les comptes autorisés et de renforcer l’authentification.

---

# Rapport TP1 SSH

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_469f56bdc3220f61ed7381b845e329f964add8fb.png>)

TP 1 :

Mise en place du protocole SSH

Services Réseaux Avancés – L3 GLSI

3/12/2026

Réalisé par :

Pape Souleye Gassama

Sommaire

Introduction 3

1. Installation du serveur SSH 3

2. Vérification du service SSH 4

3. Adresse IP du serveur 4

4. Connexion du client SSH au serveur SSH 5

5. Génération de la paire de clés SSH 6

6. Vérification des clés et envoi de la clé publique 7

7. Installation du serveur Web Apache 7

8. Mise en place du tunnel SSH 8

9. Test d’accès au serveur Web via le tunnel 9

10. Tunnel SSH pour la base de données MariaDB 10

Conclusion 10

## Introduction

Ce TP a pour objectif de comprendre comment utiliser le protocole SSH pour sécuriser l’accès à une machine distante. Nous avons installé un serveur SSH sur une machine virtuelle Ubuntu (VirtualBox), établi une connexion depuis un client Windows, généré une paire de clés SSH, puis mis en place des tunnels SSH pour faire transiter les protocoles HTTP et MariaDB à travers un canal chiffré.

## 1. Installation du serveur SSH

Sur la machine Ubuntu qui joue le rôle de serveur, nous avons installé le paquet openssh-server puis activé et démarré le service. La commande apt policy confirme que le paquet est bien installé (version 1:8.9p1-3ubuntu0.18).

Commande :

sudo apt update

sudo apt install openssh-server

sudo systemctl enable ssh

sudo systemctl start ssh

apt policy openssh-server

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_b7f2315fc90c2ca1021033104d85f4e2f8b3a4c8.png>)

Capture 1 : Vérification de l’installation d’openssh-server

## 2. Vérification du service SSH

Nous avons démarré le service puis contrôlé son état. Le service ssh est active (running) : le serveur est prêt à accepter des connexions distantes.

Commande :

service ssh start

service ssh status

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_8d505b4148b3171afc58ac5e31c150a2131e8544.png>)

Capture 2 : Service SSH actif sur le serveur

## 3. Adresse IP du serveur

Pour que le client puisse joindre le serveur, nous avons relevé l’adresse IP de la machine virtuelle. L’interface enp0s3 porte l’adresse 192.168.1.20/24.

Commande :

ip a

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_dc4503a8234ab9a974630f4bd4fc29f921231a01.png>)

Capture 3 : Adresse IP du serveur Ubuntu

## 4. Connexion du client SSH au serveur SSH

Depuis le client Windows, avec le terminal Git Bash, nous nous sommes connectés au serveur. À la première connexion, SSH demande de valider l’empreinte (fingerprint) du serveur : nous avons répondu yes, ce qui l’ajoute à la liste des hôtes connus. Après saisie du mot de passe, le message de bienvenue d’Ubuntu 22.04.5 LTS confirme la connexion.

Commande :

ssh falla@192.168.1.20

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_32a920279ef9bf90300c48066d567c8610b109fe.png>)

Capture 4 : Connexion du client Windows (Git Bash) au serveur

## 5. Génération de la paire de clés SSH

Sur le serveur, nous avons généré une paire de clés RSA (3072 bits) avec ssh-keygen, en laissant la passphrase vide. La clé privée est enregistrée dans /root/.ssh/id_rsa et la clé publique dans /root/.ssh/id_rsa.pub.

Commande :

ssh-keygen -t rsa

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_c806e36dcde6757927f73038fb76a28eee071b38.png>)

Capture 5 : Génération des clés avec ssh-keygen

## 6. Vérification des clés et envoi de la clé publique

Dans le dossier /root/.ssh, la commande ls affiche bien les fichiers de clés (id_rsa, id_rsa.pub, ainsi que id_ed25519 et id_ed25519.pub). Nous avons ensuite lancé la commande scp pour envoyer la clé publique du serveur vers la machine cliente (192.168.1.5).

Commande :

cd /root/.ssh

ls

scp id_rsa.pub fall@192.168.1.5

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_9532ddb23754fe9b5781f876c175cda20120a903.png>)

Capture 6 : Fichiers de clés présents et envoi de la clé publique avec scp

## 7. Installation du serveur Web Apache

Avant de créer le tunnel, il faut un service à atteindre sur le serveur. Nous avons installé Apache2 et vérifié son état : il est active (running) et écoute sur le port 80.

Commande :

sudo apt install apache2

systemctl status apache2

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_27c24355dfac0ac5a8494179207ef31228e51943.png>)

Capture 7 : Serveur Apache2 actif

## 8. Mise en place du tunnel SSH

Depuis le client Windows, nous avons créé le tunnel avec l’option -L : le port local 1024 du client est redirigé, à travers la connexion SSH, vers le port 80 du serveur (127.0.0.1:80). La session SSH doit rester ouverte tant que le tunnel est utilisé.

Commande :

ssh -L 1024:127.0.0.1:80 falla@192.168.1.20

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_6eff910991271fbbe21a9420f3b62e7f7643ea77.png>)

Capture 8 : Création du tunnel SSH vers le port 80 du serveur

## 9. Test d’accès au serveur Web via le tunnel

Dans le navigateur du client, nous avons ouvert http://localhost:1024. La page Apache2 Default Page – It works! s’affiche : les requêtes HTTP transitent bien par le tunnel SSH jusqu’au serveur Web Ubuntu.

Commande :

http://localhost:1024

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_6e9a2489ae8bc2d988a333e52985d76c1ffcf3df.png>)

Capture 9 : Page Apache affichée par le navigateur du client via le port 1024

## 10. Tunnel SSH pour la base de données MariaDB

Pour la base de données, nous avons créé un second tunnel : le port local 3307 est redirigé vers le port 3306 (MariaDB) du serveur. La connexion est acceptée après saisie du mot de passe (une première tentative avec un mauvais mot de passe a été refusée). Un client SQL peut alors se connecter à 127.0.0.1:3307.

Commande :

ssh -L 3307:127.0.0.1:3306 falla@192.168.1.20

![Image extraite du rapport Rapport TP1 SSH](<Rapports_TP_media/Rapport TP1 SSH_final_566f2582854feac85d7daaa8e74287d7703cfe7c.png>)

Capture 10 : Création du tunnel SSH vers le port 3306 (MariaDB)

## Conclusion

Ce TP nous a permis de mettre en place un serveur SSH sous Ubuntu, de nous y connecter depuis un client Windows et de générer des clés SSH. Nous avons ensuite utilisé le tunnel SSH (port forwarding local) pour accéder au serveur Web Apache via le port 1024 et préparer l’accès à MariaDB via le port 3307. Le tunnel SSH permet ainsi de faire transiter d’autres protocoles dans un canal chiffré, ce qui renforce la sécurité des échanges.

---

# Rapport TP DHCP

![Image extraite du rapport Rapport TP DHCP](<Rapports_TP_media/Rapport_TP_DHCP_469f56bdc3220f61ed7381b845e329f964add8fb.png>)

TP DHCP :

Déploiement de Kea DHCP avec MySQL

Services Réseaux Avancés – L3 GLSI

4/12/2026

Réalisé par :

Pape Souleye Gassama

Sommaire

Introduction 3

1. Installation et démarrage de Kea DHCP 3

2. Création de la base de données MySQL 4

3. Initialisation du schéma Kea 5

4. Configuration de Kea avec MySQL 6

5. Test d’attribution DHCP 6

6. Vérification des baux 7

7. Remarque sur le client de test 7

8. Difficultés rencontrées 7

Conclusion 8

## Introduction

Ce TP a pour objectif de déployer un serveur DHCP Kea, de l’interfacer avec une base de données MySQL et de vérifier l’enregistrement des baux DHCP. Le stockage des informations de bail (adresse IP, adresse MAC et durée du bail) est réalisé dans MySQL à la place du fichier local utilisé par défaut (backend memfile).

Nous avons installé Kea sur le serveur, créé la base kea, initialisé son schéma avec kea-admin, puis modifié la configuration du serveur pour utiliser MySQL. La validation a été réalisée avec un seul client DHCP (voir la section 7).

## 1. Installation et démarrage de Kea DHCP

Sur le serveur (Kratos), nous avons installé le paquet Kea DHCP Server puis vérifié le démarrage du service. La commande systemctl status indique que le service kea-dhcp4-server est active (running) : le démon Kea IPv4 est bien lancé.

Commandes :

sudo apt update

sudo apt install kea-dhcp4-server

systemctl status kea-dhcp4-server

![Image extraite du rapport Rapport TP DHCP](<Rapports_TP_media/Rapport_TP_DHCP_capture1.png>)

Capture 1 : Service kea-dhcp4-server actif (running)

## 2. Création de la base de données MySQL

Nous avons d’abord vérifié la version de MySQL installée (8.0.46), puis ouvert le client mysql et créé la base kea, qui accueillera les baux DHCP. La commande SHOW DATABASES confirme que la base est bien présente, à côté des bases système.

Commandes :

sudo mysql -e "SELECT VERSION();"

mysql

CREATE DATABASE kea;

SHOW DATABASES;

![Image extraite du rapport Rapport TP DHCP](<Rapports_TP_media/Rapport_TP_DHCP_capture2.png>)

Capture 2 : Création de la base kea et vérification avec SHOW DATABASES

## 3. Initialisation du schéma Kea

Avec l’outil kea-admin, nous avons créé dans la base kea les tables nécessaires au stockage : lease4 (baux IPv4), lease6 (baux IPv6) et les autres tables du schéma (lease4_stat, lease6_stat, hosts, logs, schema_version, etc.). La liste des tables apparaît sur la capture. Avant de modifier la configuration, nous avons fait une copie de sauvegarde du fichier kea-dhcp4.conf.

Commandes :

kea-admin db-init mysql -u <utilisateur> -p <mot_de_passe> -n kea

cp /etc/kea/kea-dhcp4.conf /etc/kea/kea-dhcp4.conf.bak

![Image extraite du rapport Rapport TP DHCP](<Rapports_TP_media/Rapport_TP_DHCP_capture3.png>)

Capture 3 : Tables du schéma Kea et sauvegarde du fichier de configuration

## 4. Configuration de Kea avec MySQL

Dans le fichier kea-dhcp4.conf, nous avons remplacé le backend memfile par mysql dans la section lease-database. Les baux sont désormais écrits dans la base kea et non plus dans un fichier. Le service a ensuite été redémarré pour prendre en compte la nouvelle configuration.

Fichier :

/etc/kea/kea-dhcp4.conf

Section modifiée :

"lease-database": {

"type": "mysql",

"name": "kea",

"host": "localhost",

"user": "<utilisateur>",

"password": "<mot_de_passe>"

}

Commande :

sudo systemctl restart kea-dhcp4-server

## 5. Test d’attribution DHCP

Nous avons ensuite connecté un client DHCP au réseau 192.168.1.0/24 géré par Kea. Le client a envoyé sa demande d’adresse et le serveur lui a attribué l’adresse 192.168.1.100, selon le déroulement habituel d’un échange DHCP (Discover, Offer, Request, Acknowledge). Le bail correspondant a été enregistré par Kea dans MySQL, comme nous le vérifions à l’étape suivante.

## 6. Vérification des baux

Pour vérifier l’enregistrement du bail, nous avons interrogé la table lease4 de la base kea. La requête affiche l’adresse IP, l’adresse MAC (en hexadécimal), la durée du bail, sa date d’expiration et son état.

Commande :

mysql -e "USE kea; SELECT INET_NTOA(address) AS ip, HEX(hwaddr) AS mac, valid_lifetime, expire, state FROM lease4;"

![Image extraite du rapport Rapport TP DHCP](<Rapports_TP_media/Rapport_TP_DHCP_capture4.png>)

Capture 4 : Bail enregistré dans la table lease4

La table contient un seul bail, celui de notre client de test :

| Champ | Valeur | Signification |
| --- | --- | --- |
| ip | 192.168.1.100 | Adresse IP attribuée au client |
| mac | 782B469C928A | Adresse MAC du client |
| valid_lifetime | 3600 | Durée du bail, en secondes (1 heure) |
| expire | 2026-12-04 14:15:03 | Date et heure d’expiration du bail |
| state | 0 | État du bail (0 : bail valide) |

## 7. Remarque sur le client de test

L’énoncé prévoyait deux machines clientes. Dans notre environnement de travail, la validation complète a été réalisée avec un seul client DHCP. Le serveur Kea a correctement attribué l’adresse 192.168.1.100 et les informations du bail ont été enregistrées dans MySQL, ce qui valide le fonctionnement attendu.

## 8. Difficultés rencontrées

Conflit MariaDB / MySQL. D’anciennes données MariaDB étaient présentes et sont entrées en conflit avec MySQL, ce qui a provoqué un blocage du service MySQL (mode FROZEN). Après sauvegarde des anciennes données et réinitialisation de MySQL, le fonctionnement a été rétabli.

Erreur de privilèges. Une erreur de privilèges est apparue lors de l’exécution de kea-admin. Elle a été corrigée, ce qui a permis de créer le schéma de la base.

## Conclusion

Ce TP nous a permis de déployer un serveur DHCP Kea, de le relier à une base MySQL et de contrôler le stockage des baux. Après l’installation du service, la création de la base kea et l’initialisation de son schéma, le remplacement du backend memfile par mysql a rendu les baux persistants dans la table lease4. Avec un seul client de test, le serveur a attribué l’adresse 192.168.1.100 et le bail (adresse IP, adresse MAC et durée de 3600 secondes) a bien été enregistré dans MySQL, ce qui valide le fonctionnement attendu.

---

# Rapport TP noVNC PSG

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_1324aa7a564c1e673fa9b03bdd5a296f8ac9a25c.png>)

TP : Mise en place

d’un accès noVNC

Contrôle à distance

via un navigateur web

Services Réseaux Avancés

L3 GLSI | 2026-2027

4/12/2026

Réalisé par :

Pape Souleye Gassama

Sommaire

Introduction 2

1. Installation de Git 2

2. Téléchargement de noVNC depuis GitHub 3

3. Vérification du contenu de noVNC 3

4. Installation de Websockify 4

5. Vérification de la session VNC 5

6. Lancement du proxy noVNC 5

7. Accès à noVNC depuis le navigateur (sans tunnel) 6

8. Création du tunnel SSH pour noVNC 7

9. Accès à noVNC via le tunnel SSH 8

Questions de réflexion 8

Conclusion 9

## Introduction

Ce TP a pour objectif de mettre en place un accès noVNC afin de contrôler à distance le bureau d'une machine Linux depuis un simple navigateur web, sans installer de client VNC sur le poste. noVNC s'appuie sur le serveur VNC TigerVNC déjà configuré lors du TP précédent et sur Websockify, puis l'accès est sécurisé par un tunnel SSH. L'environnement utilisé est le suivant :

| Serveur | Ubuntu 22.04.5 LTS, machine virtuelle VirtualBox (Kratos), IP 192.168.1.32 |
| --- | --- |
| Client | Windows, navigateur Microsoft Edge, Git Bash / terminal pour SSH |
| Serveur VNC | TigerVNC, session sur le display :2 (port 5902) |
| noVNC | Dépôt GitHub cloné dans /opt/noVNC |
| Passerelle web | Websockify (via novnc_proxy), port 6080 |
| Sécurisation | Tunnel SSH : port local 6080 vers port 6080 du serveur |

## 1. Installation de Git

noVNC est téléchargé depuis un dépôt GitHub : nous installons donc d'abord Git. Le message affiché signale seulement un paquet devenu inutile (libreoffice-ogltrans), sans conséquence pour la suite.

Commande :

apt install git -y

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_5dead03c6a2ccc0add5ba9aa62def6533f6bf301.png>)

Figure 1 : Installation de Git

## 2. Téléchargement de noVNC depuis GitHub

Nous nous plaçons dans le répertoire /opt, puis nous clonons le dépôt officiel de noVNC. Le clonage se termine avec succès (résolution des deltas à 100 %).

Commande :

cd /opt

git clone https://github.com/novnc/noVNC.git

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_b83b03f4730d46ec223b50d76582b5e9220f61fc.png>)

Figure 2 : Clonage du dépôt noVNC

## 3. Vérification du contenu de noVNC

Nous entrons dans le dossier /opt/noVNC et nous listons son contenu. On y trouve les pages vnc.html et vnc_lite.html, le dossier utils (qui contient le script novnc_proxy), ainsi que les dossiers app et core.

Commande :

cd /opt/noVNC

ls

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_944a642907c72f420f930276a84bfe40c98920ed.png>)

Figure 3 : Contenu du répertoire /opt/noVNC

## 4. Installation de Websockify

Websockify fait le lien entre le navigateur, qui communique en WebSocket, et le serveur VNC, qui utilise une connexion TCP classique. Nous installons d'abord pip pour Python 3, puis le paquet websockify. Ses dépendances (numpy, redis, jwcrypto…) sont téléchargées automatiquement.

Commande :

apt install python3-pip -y

pip3 install websockify

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_4ed25ed1b5289827286848ef62125d769305fcca.png>)

Figure 4 : Installation de python3-pip

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_c2bc454fb41fbaea1b21fd8236c29dcd7a101948.png>)

Figure 5 : Installation de websockify avec pip3

## 5. Vérification de la session VNC

noVNC a besoin d'une session VNC active. En relançant la commande, le système indique qu'un serveur Xtigervnc tourne déjà sur le display :2 : la session créée lors du TP VNC est donc toujours disponible. Ce display correspond au port 5902. Les avertissements « locale » n'ont aucune incidence.

Commande :

vncserver :2

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_f0ae628a41e9a5c4bc1bed7dc835cec3b3f4ab5b.png>)

Figure 6 : Session VNC déjà active sur le display :2

## 6. Lancement du proxy noVNC

Nous démarrons le proxy noVNC en lui indiquant le port du serveur VNC (5902). Le serveur web et le proxy WebSocket écoutent sur le port 6080 et redirigent les connexions vers localhost:5902. L'absence de certificat (self.pem) signifie que la connexion n'est pas chiffrée en HTTPS ; nous y remédierons avec un tunnel SSH.

Commande :

cd /opt/noVNC

./utils/novnc_proxy --vnc localhost:5902

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_610c9a170c8764ff6129a79d7431b303933cfa07.png>)

Figure 7 : Démarrage du proxy noVNC sur le port 6080

## 7. Accès à noVNC depuis le navigateur (sans tunnel)

Depuis le navigateur du client Windows, nous accédons à noVNC en utilisant directement l'adresse IP du serveur. La page d'accueil noVNC s'affiche avec le bouton « Connect ». Le navigateur signale toutefois « Not secure » et « Running without HTTPS is not recommended » : sans protection supplémentaire, les échanges circulent en clair sur le réseau.

Commande :

http://192.168.1.32:6080/vnc.html

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_552ea62e8d5147fcb83fad64c5d1527366457e7c.png>)

Figure 8 : Accès direct à noVNC (connexion non sécurisée)

## 8. Création du tunnel SSH pour noVNC

Pour sécuriser l'accès, nous créons depuis le client Windows un tunnel SSH qui redirige le port local 6080 vers le port 6080 du serveur. À la première connexion, l'empreinte de la clé du serveur est acceptée (yes), puis le mot de passe de l'utilisateur falla est saisi. Le message de bienvenue d'Ubuntu confirme la connexion. Cette fenêtre doit rester ouverte pendant toute l'utilisation de noVNC.

Commande :

ssh -L 6080:127.0.0.1:6080 falla@192.168.1.32

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_eac965e3a4fe8dcd250c956101f7fdfbb8f5cca3.png>)

Figure 9 : Création du tunnel SSH vers le port 6080

## 9. Accès à noVNC via le tunnel SSH

Le navigateur utilise maintenant l'adresse locale localhost:6080. Le trafic passe par le tunnel SSH chiffré jusqu'au serveur. La page noVNC s'affiche, et l'avertissement lié à l'absence de HTTPS a disparu : la connexion est désormais protégée par le tunnel.

Commande :

http://localhost:6080/vnc.html

![Image extraite du rapport Rapport TP noVNC PSG](<Rapports_TP_media/Rapport_TP_noVNC_PSG_final_5352007b116e955ee7ecb9959f22f337796ff016.png>)

Figure 10 : Accès à noVNC via le tunnel SSH (localhost:6080)

## Questions de réflexion

Quelle est l'utilité de Websockify dans l'architecture de noVNC ?

Un navigateur ne peut pas ouvrir directement une connexion TCP brute vers un serveur VNC : il ne sait communiquer qu'en HTTP et en WebSocket. Websockify joue le rôle de passerelle : il reçoit les connexions WebSocket du navigateur et les convertit en connexions TCP vers le serveur VNC, et inversement.

Quelles sont les différences entre noVNC et les autres clients VNC standards ?

noVNC est un client écrit en HTML5 et JavaScript qui s'exécute dans le navigateur, alors que les clients standards (TigerVNC Viewer, RealVNC Viewer) sont des applications à installer sur le poste. noVNC a aussi besoin de Websockify côté serveur, ce qui n'est pas le cas des clients natifs.

Quels sont les avantages et inconvénients de noVNC par rapport à une application VNC native ?

Avantages : aucune installation côté client, accès depuis n'importe quel système disposant d'un navigateur, mise en place rapide. Inconvénients : un composant supplémentaire à installer et à maintenir (Websockify), des performances et des fonctionnalités généralement plus limitées qu'un client natif, et une connexion non chiffrée en l'absence de HTTPS, ce qui impose ici l'usage d'un tunnel SSH.

## Conclusion

Ce TP a permis de mettre en place noVNC sur un serveur Ubuntu : téléchargement de noVNC depuis GitHub, installation de Websockify, lancement du proxy sur le port 6080 en direction de la session VNC (port 5902), puis accès depuis un navigateur. L'accès direct par l'adresse IP n'est pas chiffré, comme l'indique l'avertissement du navigateur. En passant par un tunnel SSH (localhost:6080), le trafic est transporté dans un canal chiffré. noVNC offre ainsi une solution de prise de contrôle à distance pratique et multiplateforme, à condition de la protéger par un tunnel SSH ou par HTTPS.

---

# Rapport TP VNC PSG

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_469f56bdc3220f61ed7381b845e329f964add8fb.png>)

TP : Configuration et

utilisation de VNC

Sécurisation par tunnel SSH

Services Réseaux Avancés

L3 GLSI | 2026-2027

4/12/2026

Réalisé par :

Pape Souleye Gassama

Sommaire

Introduction 2

1. Mise à jour du système 2

2. Installation du serveur TigerVNC 3

3. Installation de l'environnement de bureau XFCE 3

4. Initialisation du serveur VNC 4

5. Création du tunnel SSH depuis le client Windows 5

6. Lancement du client TigerVNC Viewer 5

7. Authentification VNC 6

8. Test de la connexion 6

Conclusion 7

## Introduction

Ce TP a pour objectif de configurer un serveur VNC sur une machine Linux afin de permettre la prise de contrôle distante de son bureau depuis un client Windows, puis de sécuriser cette connexion en la faisant transiter par un tunnel SSH. L'environnement utilisé est le suivant :

| Serveur | Ubuntu 22.04.5 LTS, machine virtuelle VirtualBox (Kratos), IP 192.168.1.31 |
| --- | --- |
| Client | Windows |
| Serveur VNC | TigerVNC 1.12.0 (tigervnc-standalone-server) |
| Environnement de bureau | XFCE 4.16 |
| Client VNC | TigerVNC Viewer |
| Tunnel | SSH, port local 5902 vers port 5902 du serveur |

## 1. Mise à jour du système

Avant toute installation, nous mettons à jour la liste des paquets et le système Ubuntu afin de travailler avec des versions à jour des logiciels.

Commande :

apt update && apt upgrade -y

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_61c465e49298643cbfdbe29ad3a0c4ba5c9b70e8.png>)

Figure 1 : Mise à jour du système Ubuntu

## 2. Installation du serveur TigerVNC

TigerVNC est le serveur VNC retenu pour ce TP. Le message affiché indique que le paquet est déjà installé dans sa version la plus récente (1.12.0).

Commande :

apt install tigervnc-standalone-server -y

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_544071b212ada820a45615e0b6e9269d3584b063.png>)

Figure 2 : Installation de tigervnc-standalone-server

## 3. Installation de l'environnement de bureau XFCE

Le serveur étant utilisé sans interface graphique, nous installons XFCE, un environnement de bureau léger. Les paquets xfce4 et xfce4-goodies sont déjà à jour.

Commande :

apt install xfce4 xfce4-goodies -y

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_436f6e5858ba557541fab8a6d5a43445cd07846e.png>)

Figure 3 : Installation de XFCE

## 4. Initialisation du serveur VNC

Le lancement de la session VNC crée le bureau distant. Le serveur indique qu'il écoute sur le port 5902 : le port VNC correspond à 5900 plus le numéro de display (:2). Les avertissements « locale » affichés par Perl n'ont aucune incidence sur le fonctionnement. Le mot de passe VNC est stocké dans /root/.vnc/passwd.

Commande :

vncserver :2

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_521bab9eafd8e72497732a3fe3ba1e0a6fb7fe2d.png>)

Figure 4 : Démarrage de la session VNC :2 (port 5902)

## 5. Création du tunnel SSH depuis le client Windows

Pour sécuriser la connexion, nous créons depuis le client Windows un tunnel SSH qui redirige le port local 5902 vers le port 5902 du serveur. À la première connexion, l'empreinte de la clé du serveur est acceptée (yes), puis le mot de passe de l'utilisateur falla est saisi. Le message de bienvenue d'Ubuntu confirme la connexion. Cette fenêtre doit rester ouverte pendant toute la session VNC.

Commande :

ssh -L 5902:127.0.0.1:5902 falla@192.168.1.31

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_1f3cd548c3c6bbc1ab1494e8405e7347ea271e78.png>)

Figure 5 : Création du tunnel SSH vers le port 5902

## 6. Lancement du client TigerVNC Viewer

Sur le client Windows, nous ouvrons TigerVNC Viewer. Au lieu de l'adresse IP du serveur, nous saisissons localhost:5902 : le client envoie ainsi son trafic dans le tunnel SSH.

Commande :

localhost:5902

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_8ac2c2b094990e3f0d6a5d571fc7422a53b55ed9.png>)

Figure 6 : Saisie de l'adresse localhost:5902 dans TigerVNC Viewer

## 7. Authentification VNC

Le client demande le mot de passe VNC défini lors de la configuration du serveur. L'avertissement « This connection is not secure » vient du fait que le protocole VNC n'assure pas lui-même le chiffrement ; la protection est ici apportée par le tunnel SSH qui chiffre l'ensemble des échanges.

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_b844358681a4bb6a416bac42c884be19a404b920.png>)

Figure 7 : Authentification VNC

## 8. Test de la connexion

Une fois le mot de passe validé, le bureau XFCE de la machine Ubuntu s'affiche dans la fenêtre TigerVNC (session Kratos.myguest.virtualbox.org:2). La prise de contrôle distante via le tunnel SSH fonctionne correctement.

![Image extraite du rapport Rapport TP VNC PSG](<Rapports_TP_media/Rapport_TP_VNC_PSG_final_f852971d0e9e46719231fac4b4ca5e5891ad0c0e.png>)

Figure 8 : Bureau XFCE du serveur affiché sur le client Windows

## Conclusion

Ce TP a permis de mettre en place un serveur VNC TigerVNC avec l'environnement de bureau XFCE sur Ubuntu, puis d'y accéder depuis un client Windows avec TigerVNC Viewer. La connexion a été sécurisée grâce à un tunnel SSH : le client se connecte à localhost:5902 et le trafic VNC, normalement non chiffré, est transporté dans le canal chiffré de SSH jusqu'au serveur. Nous maîtrisons désormais l'installation d'un serveur VNC, le lien entre numéro de display et port, ainsi que le principe du port forwarding SSH pour protéger un service.

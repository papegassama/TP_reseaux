#!/bin/bash
set -euo pipefail

INTERFACE="enp0s8"
CLIENT="192.168.56.50"
PORT="445"

DOSSIER="/var/lib/smarttech-capture"
SORTIE="$DOSSIER/smarttech-auto-capture.pcap"

case "${1:-}" in

    capture)
        TEMP=$(mktemp "$DOSSIER/capture-XXXXXX.pcap")

        chown tcpdump:tcpdump "$TEMP"
        chmod 600 "$TEMP"

        set +e

        timeout --signal=INT 20 /usr/bin/tcpdump \
            -i "$INTERFACE" \
            -nn \
            -s 0 \
            -c 150 \
            -w "$TEMP" \
            "host $CLIENT and tcp port $PORT"

        CODE=$?

        set -e

        if [ "$CODE" -ne 0 ] && [ "$CODE" -ne 124 ]; then
            echo "[ERREUR] Capture echouee : code $CODE"
            rm -f "$TEMP"
            exit "$CODE"
        fi

        # Verifier que la capture contient des paquets
        TAILLE=$(stat -c %s "$TEMP")

        if [ "$TAILLE" -le 24 ]; then
            echo "[ERREUR] Capture vide"
            rm -f "$TEMP"
            exit 1
        fi

        mv -f "$TEMP" "$SORTIE"

        echo "[OK] Capture enregistree"
        ;;

    analyse)
        if [ ! -f "$SORTIE" ]; then
            echo "[ERREUR] Aucune capture disponible"
            exit 1
        fi

        echo "=== ANALYSE SMB3 ==="

        /usr/bin/tshark \
            -r "$SORTIE" \
            -Y "tcp contains fd:53:4d:42" \
            -T fields \
            -e frame.number

        echo "=== VERIFICATION DU CHIFFREMENT ==="

        /usr/bin/tshark \
            -r "$SORTIE" \
            -Y "tcp contains fd:53:4d:42" \
            -V |
            grep -A 15 "SMB2 Transform Header"

        ;;

    *)
        echo "Usage: $0 {capture|analyse}"
        exit 1
        ;;

esac

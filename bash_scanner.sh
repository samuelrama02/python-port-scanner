#!/bin/bash

# Check if the user provided both the Target IP and the NSE Script name
if [ -z "$1" ] || [ -z "$2" ]; then
    echo "[-] Error: Missing arguments!"
    echo "[*] Usage: $0 <Target_IP> <NSE_Script_Name>"
    echo "[*] Example: $0 192.168.1.1 ssh2-enum-algos"
    exit 1
fi

TARGET_IP=$1
SCRIPT_NAME=$2

echo "=================================================="
echo "[*] Starting Nmap NSE Scan..."
echo "[*] Target IP   : $TARGET_IP"
echo "[*] NSE Script  : $SCRIPT_NAME"
echo "=================================================="

# Run Nmap scan with the specified NSE script
# -sV enables service version detection, which many scripts rely on
nmap -sV --script="$SCRIPT_NAME" "$TARGET_IP"

echo "=================================================="
echo "[+] Scan Completed Successfully!"
echo "=================================================="

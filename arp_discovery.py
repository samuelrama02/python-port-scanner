#!/usr/bin/env python3
import ipaddress
from scapy.all import ARP, Ether, srp, conf

def get_gateway_and_class():
    # Get the default gateway from Scapy's routing table
    gateway_ip = conf.route.route("0.0.0.0")[2]
    
    # Determine the IP class based on the first octet
    first_octet = int(gateway_ip.split('.')[0])
    if 1 <= first_octet <= 126:
        ip_class = "Class A"
        network_range = f"{gateway_ip.split('.')[0]}.0.0.0/8"
    elif 128 <= first_octet <= 191:
        ip_class = "Class B"
        network_range = f"{'.'.join(gateway_ip.split('.')[:2])}.0.0/16"
    elif 192 <= first_octet <= 223:
        ip_class = "Class C"
        network_range = f"{'.'.join(gateway_ip.split('.')[:3])}.0/24"
    else:
        ip_class = "Special/Experimental Range"
        network_range = None

    return gateway_ip, ip_class, network_range

def scan_network(network_range):
    print(f"[*] Scanning local network: {network_range}...")
    
    # Create ARP request packet
    arp = ARP(pdst=network_range)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether/arp

    # Send packet and receive responses
    result = srp(packet, timeout=3, verbose=0)[0]

    # Parse and display active hosts
    print("\n[+] Active hosts found:")
    print(f"{'IP Address':<16} | {'MAC Address'}")
    print("-" * 40)
    for sent, received in result:
        print(f"{received.psrc:<16} | {received.hwsrc}")

if __name__ == "__main__":
    try:
        gateway, ip_class, net_range = get_gateway_and_class()
        print(f"[+] Default Gateway IP: {gateway}")
        print(f"[+] IP Class          : {ip_class}")
        print("-" * 40)
        
        if net_range:
            scan_network(net_range)
        else:
            print("[-] Cannot scan: Non-standard local network class.")
            
    except PermissionError:
        print("[-] Error: This script requires root privileges to send raw packets. Run with 'sudo'.")
    except Exception as e:
        print(f"[-] An error occurred: {e}")

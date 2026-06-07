import nmap

def nmap_port_scanner():
    nm = nmap.PortScanner()
    target = input("Enter the target IP address: ")
    ports = input("Enter the port range (e.g., 20-80): ")
    
    print(f"\nScanning {target} using python-nmap...")
    nm.scan(target, ports)
    
    for host in nm.all_hosts():
        print(f"Host: {host} ({nm[host].hostname()})")
        print(f"State: {nm[host].state()}")
        for proto in nm[host].all_protocols():
            print(f"Protocol: {proto}")
            lport = nm[host][proto].keys()
            for port in lport:
                print(f"Port: {port}\tState: {nm[host][proto][port]['state']}")

if name == "main":
    nmap_port_scanner()

import socket
import sys
from datetime import datetime

def scan_port(target, port):
    """Tente de se connecter à un port et retourne True si ouvert"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((target, port))
        sock.close()
        return result == 0
    except socket.error:
        return False
    
def scan_multiple_ports(target, start_port=1, end_port=1000):
    """Scanne une plage de ports et affiche les ports ouverts"""
    open_ports = []
    
    for port in range(start_port, end_port + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((target, port))
            sock.close()
            
            if result == 0:
                service = get_service_name(port)
                open_ports.append((port, service))
        except socket.error:
            continue  
    return open_ports
    
def get_service_name(port):
    """Retourne le nom du service associé au port"""
    services = {
        21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
        53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
        443: "HTTPS", 3306: "MySQL", 3389: "RDP", 5432: "PostgreSQL"
        }
    return services.get(port, "Inconnu")

def main():
    target = input("Entrez l'adresse IP cible: ")
    # Validation de l'IP
    try:
        socket.inet_aton(target)
    except socket.error:
        print("Adresse IP invalide!")
        sys.exit(1)
        print(f"\n[*] Scan de {target} démarré à {datetime.now()}")
        print("-" * 50)
    # Scanner les ports communs
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 3389, 5432, 8080, 8443]
    open_ports = []

    for port in common_ports:
        if scan_port(target, port):
            service = get_service_name(port)
            print(f"[+] Port {port} OUVERT ({service})")
            open_ports.append((port, service))
    print("-" * 50)
    print(f"[*] Scan terminé. {len(open_ports)} port(s) ouvert(s)")
    
if __name__ == "__main__":
    main()
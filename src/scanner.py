import socket
import time
from concurrent.futures import ThreadPoolExecutor
import sys

def scan_port(ip_nom:str, port:int):
    with socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM) as s:
        if s.connect_ex == 0 :
            return port
    return None


port = range(1,1024)

def scan_tcp(ip_nom:str):
    try: 
        ip = socket.gethostbyname(ip_nom)
        print(f"Scanning {ip_nom}...")
    except socket.gaierror as ex:
        print("Hostname could not be resolved: ",ex)
        return

    try :
        for port in range(1, 1024):
            
            with socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM) as s:
                s.settimeout(0.2)
                resultat = s.connect_ex((ip, port))
                if resultat == 0 :
                    print(f"--> Port {port}/TCP ouvert. \n")
                print(port)
        print("Scan completed successfully")

    except KeyboardInterrupt:
        print("Scan is stopping...")
        time.sleep(1)
        print("Scan completed successfully")
    
if __name__ == "__main__" : 
    
    if len(sys.argv) != 2:
        print("Usage : python scanner.py <target ip or hostname>")
        sys.exit(1)
        
    ip = sys.argv[1]
    scan_tcp(ip)
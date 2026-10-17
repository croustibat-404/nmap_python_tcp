import socket
import time
from concurrent.futures import ThreadPoolExecutor
import sys

def scan_port(ip_nom:str, port:int): # fonction pour pouvoir appliquer les threads
    with socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM) as s: # créé un socket TCP
        s.settimeout(0.5) # timeout de 0.5 secondes pour ne pas attendre trop longtemps
        if s.connect_ex((ip_nom,port)) == 0 :
            return port # si le port est ouvert, on retourne le port
    return None


ports = range(1,1024) # la plage de ports à scanner (1 à 1023)

def scan_tcp(ip_nom:str): # fonction pour scanner les ports TCP d'une IP ou d'un nom de domaine
    try: 
        ip = socket.gethostbyname(ip_nom)
        print(f"Scanning {ip_nom}...") # on affiche l'IP de la cible (fonctionne même si un nom de domaine est donné)
    except socket.gaierror as ex:
        print("Hostname could not be resolved: ",ex)
        return
    try :
        with ThreadPoolExecutor(max_workers=200) as executor: # on utilise un ThreadPoolExecutor pour gérer les threads 
            futures = [executor.submit(scan_port, ip, port) for port in ports] # on soumet les tâches de scan de port au ThreadPoolExecutor
            for future in futures:
                if future.result() is not None:
                    print(f"--> Port {future.result()}/TCP ouvert") # on affiche les ports ouverts

    except KeyboardInterrupt:
        executor.shutdown(wait=False, cancel_futures=True)
        print("Scan is stopping...")
        time.sleep(1) # si l'utilisateur interrompt le scan, on arrête le ThreadPoolExecutor et on affiche un message
    print("Scan completed successfully")
    
if __name__ == "__main__" : 
    
    if len(sys.argv) != 2:
        print("Usage : python scanner.py <target ip or hostname>")
        sys.exit(1)
        
    ip = sys.argv[1]
    scan_tcp(ip)
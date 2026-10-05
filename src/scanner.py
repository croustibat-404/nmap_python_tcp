import socket
import time
from concurrent.futures import ThreadPoolExecutor
import sys

def scan_port(ip_nom:str, port:int):
    with socket.socket(family=socket.AF_INET, type=socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        if s.connect_ex((ip_nom,port)) == 0 :
            return port
    return None


ports = range(1,1024)

def scan_tcp(ip_nom:str):
    try: 
        ip = socket.gethostbyname(ip_nom)
        print(f"Scanning {ip_nom}...")
    except socket.gaierror as ex:
        print("Hostname could not be resolved: ",ex)
        return
    try :
        with ThreadPoolExecutor(max_workers=200) as executor:
            futures = [executor.submit(scan_port, ip, port) for port in ports]
            for future in futures:
                if future.result() is not None:
                    print(f"--> Port {future.result()}/TCP ouvert")

    except KeyboardInterrupt:
        executor.shutdown(wait=False, cancel_futures=True)
        print("Scan is stopping...")
        time.sleep(1)
    print("Scan completed successfully")
    
if __name__ == "__main__" : 
    
    if len(sys.argv) != 2:
        print("Usage : python scanner.py <target ip or hostname>")
        sys.exit(1)
        
    ip = sys.argv[1]
    scan_tcp(ip)
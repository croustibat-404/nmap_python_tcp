from concurrent.futures import ThreadPoolExecutor
import time

def tache_longue(duree):
    print(f"Début de la tâche pour {duree} secondes")
    time.sleep(duree)
    return f"Tâche terminée après {duree} secondes"

# Création d'un ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=3) as executor:
    durees = [2, 3, 1, 4]
    # Soumission des tâches au pool
    futures = [executor.submit(tache_longue, duree) for duree in durees]

    # Récupération des résultats
    for future in futures:
        print(future.result())
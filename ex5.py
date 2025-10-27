def find_divisible_numbers():
    print("Programme pour trouver les nombres divisibles par 7 et multiples de 5")
    print("Entre 1500 et 2700 (inclus)\n")
    
    # Liste pour stocker les résultats
    results = []
    
    # Parcourir la plage de 1500 à 2700 (inclus)
    for x in range(1500, 2701):
        # Vérifier si le nombre est divisible par 7 ET multiple de 5
        if x % 7 == 0 and x % 5 == 0:
            results.append(x)
    
    # Afficher les résultats
    print(f"Nombres trouvés ({len(results)} au total) :")
    
    # Afficher les nombres séparés par des virgules
    print(','.join(map(str, results)))
    
    print(f"\nExplication :")
    print(f"Un nombre est divisible par 7 si le reste de la division par 7 est 0 (x % 7 == 0)")
    print(f"Un nombre est multiple de 5 si le reste de la division par 5 est 0 (x % 5 == 0)")
    print(f"Nous cherchons les nombres qui satisfont les deux conditions simultanément.")
   

if __name__ == "__main__":
    find_divisible_numbers()

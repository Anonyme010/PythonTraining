def count_even_odd():
    print("Programme pour compter les nombres pairs et impairs dans une série")
    
    input_str = input("Entrez une série de nombres séparés par des virgules (ex: 1,2,3,4,5) : ")
    
    try:
        # Convertir l'entrée en liste de nombres
        numbers = [int(x.strip()) for x in input_str.split(',')]
    except ValueError:
        print("Erreur : Veuillez entrer des nombres valides séparés par des virgules.")
        return
    
    # Compter les nombres pairs et impairs
    even_count = 0
    odd_count = 0
    
    for num in numbers:
        if num % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    
    # Afficher les résultats
    print(f"\nSérie de nombres : {tuple(numbers)}")
    print(f"Nombre de nombres pairs : {even_count}")
    print(f"Nombre de nombres impairs : {odd_count}")
    
if __name__ == "__main__":
    count_even_odd()


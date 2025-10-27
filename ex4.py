def plus_one():
    # Demander d'input
    input_str = input("Entrez les chiffres séparés par des virgules (ex: 1,2,3) : ")
    
   # Convertir l'entrée en liste d'entiers
    try:
        digits = [int(x.strip()) for x in input_str.split(',')]

        # Vérifier que chaque élément est un seul chiffre (0–9)
        for x in input_str.split(','):
            x = x.strip()
            if not (x.isdigit() and len(x) == 1):
                print("Erreur : chaque élément doit être un seul chiffre (ex: 1,2,3).")
                return

    except ValueError:
        print("Erreur : Veuillez entrer des chiffres valides séparés par des virgules.")
        return
    
    # Ajouter 1 au grand entier représenté par le tableau
    result = digits[:]  # Copie du tableau original
    
    # Commencer par le dernier chiffre (le moins significatif)
    i = len(result) - 1
    
    # Ajouter 1 et gérer les retenues
    while i >= 0:
        if result[i] < 9:
            # Pas de retenue nécessaire
            result[i] += 1
            break
        else:
            # Retenue nécessaire : 9 devient 0
            result[i] = 0
            i -= 1
    
    # Si on est sorti de la boucle avec i = -1, cela signifie que tous les chiffres étaient 9
    # Il faut ajouter un 1 au début
    if i == -1:
        result = [1] + result
    
    # Afficher le résultat
    print(f'\nEntrée : chiffres = {digits}')
    print(f'Sortie : {result}')
    
    # Calculer les valeurs pour l'explication
    original_number = int(''.join(map(str, digits)))
    new_number = original_number + 1
    
    print(f'Explication : Le tableau représente l\'entier {original_number}.')
    print(f'Incrémenter de un donne {original_number} + 1 = {new_number}.')
    print(f'Ainsi, le résultat devrait être {result}.')
    
    return result


if __name__ == "__main__":
    plus_one()

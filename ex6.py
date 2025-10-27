def convert_temperature():
    print("Programme de conversion de température")
    print("Format d'entrée : nombre suivi de F/f (Fahrenheit) ou C/c (Celsius)")
    print("Exemples : 45F, 102C, 32f, 0c\n")
    
    temp = input("Saisissez la température que vous souhaitez convertir ? (par exemple, 45F, 102C etc.) : ")
    
    # Vérifier que l'entrée n'est pas vide
    if not temp:
        print("Erreur : Entrée vide. Veuillez saisir une température valide.")
        return
    
    # Extraire l'unité (dernier caractère)
    unit = temp[-1].upper()
    
    # Vérifier que l'unité est valide
    if unit not in ['F', 'C']:
        print("Erreur : Unité non valide. Utilisez F ou C.")
        return
    
    # Extraire la partie numérique
    try:
        number_part = temp[:-1] # Prendre tout sauf le dernier caractère
        temperature = float(number_part)
    except ValueError:
        print("Erreur : Format non valide. Utilisez un nombre suivi de F ou C (sans espace).")
        return
    
    # Effectuer la conversion
    if unit == 'F':
        # Fahrenheit vers Celsius: C = (F - 32) * 5/9
        celsius = (temperature - 32) * 5 / 9
        print(f"La température en Celsius est de {celsius:.0f} degrés.")
    else:  # unit == 'C'
        # Celsius vers Fahrenheit: F = C * 9/5 + 32
        fahrenheit = temperature * 9 / 5 + 32
        print(f"La température en Fahrenheit est de {fahrenheit:.0f} degrés.")


if __name__ == "__main__":
    convert_temperature()

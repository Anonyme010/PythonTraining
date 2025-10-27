def length_of_last_word():
    # Demander d'Input
    s = input("Entrez une phrase : ")

    # Enlever les espaces au début et à la fin, puis diviser par les espaces tant que une liste de mots
    words = s.strip().split()

    if words:
        last_word = words[-1]  # Dernier mot
        length = len(last_word)
        print(f'\nEntrée : "{s}"')
        print(f"Sortie : {length}")
        print(f'Explication : Le dernier mot est "{last_word}" avec une longueur de {length}.')
    else:
        print("\nAucun mot détecté — la phrase est vide ou ne contient que des espaces.")


if __name__ == "__main__":
    length_of_last_word()
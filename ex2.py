def score_of_string():
    s = input("Entrez une chaîne : ")

    # si la chaîne est trop courte ou a un seul caractère, le score est 0
    if len(s) < 2:
        print("\nLe score est 0 (chaîne trop courte pour comparer).")
        return 0

    score = 0

    # boucle à travers la chaîne et calculer la somme des différences absolues
    for i in range(len(s) - 1):
        # ord() donne la valeur ASCII d'un caractère
        diff = abs(ord(s[i]) - ord(s[i + 1]))
        score += diff

    # Affichage du résultat
    print(f'\nEntrée : "{s}"')
    print(f"Score : {score}")



    return score


if __name__ == "__main__":
    score_of_string()

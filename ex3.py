def roman_to_int():
    s = input("Entrez un chiffre romain : ").upper()

    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    total = 0
    i = 0

    while i < len(s):
        # Gérer les groupes de I, II, III
        if s[i] == 'I':
            count_I = 1
            while i + count_I < len(s) and s[i + count_I] == 'I':
                count_I += 1
            group_value = count_I  # I=1, II=2, III=3

            # Si le caractère suivant existe et est plus grand, alors on soustrait le groupe
            if i + count_I < len(s) and roman_values[s[i + count_I]] > 1:
                total += roman_values[s[i + count_I]] - group_value
                i += count_I + 1
                continue
            else:
                total += group_value
                i += count_I
                continue

        # Cas normal de soustraction pour les autres symboles
        if i + 1 < len(s) and roman_values[s[i]] < roman_values[s[i + 1]]:
            total -= roman_values[s[i]]
        else:
            total += roman_values[s[i]]
        i += 1

    print(f'\nEntrée : "{s}"')
    print(f'Sortie : {total}')
    print(f'Explication : Le nombre romain \"{s}\" correspond à {total}.')
    return total


if __name__ == "__main__":
    roman_to_int()

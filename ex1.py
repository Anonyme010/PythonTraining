def longest_palindrome():
    s = input("Entrez une chaîne : ")

    def expand_around_center(left, right):
        """Étend autour du centre pour trouver le plus grand palindrome"""
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return s[left + 1:right]        #s[a:b] → includes a, excludes b

    if not s:
        print("\nChaîne vide - aucun palindrome trouvé.")
        return ""

    longest = ""

    for i in range(len(s)):
        # Cas 1 : palindrome de longueur impaire (centre sur un seul caractère)
        palindrome1 = expand_around_center(i, i)

        # Cas 2 : palindrome de longueur paire (centre entre deux caractères)
        palindrome2 = expand_around_center(i, i + 1)

        # Choisir le plus long des deux
        if len(palindrome1) > len(longest):
            longest = palindrome1
        if len(palindrome2) > len(longest):
            longest = palindrome2

    # Affichage du résultat
    print(f'\nEntrée : s = "{s}"')
    print(f'Sortie : "{longest}"')
    print(f'Explication : Le palindrome le plus long trouvé est "{longest}" avec une longueur de {len(longest)}.')

    return longest


if __name__ == "__main__":
    longest_palindrome()

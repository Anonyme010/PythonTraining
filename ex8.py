def fizzbuzz_game():
    print("Programme FizzBuzz de 1 à 50")
    print("Règles :")
    print("- Multiples de 3 : Fizz")
    print("- Multiples de 5 : Buzz") 
    print("- Multiples de 3 ET 5 : FizzBuzz")
    print("- Autres nombres : le nombre lui-même")
    print("\nRésultat :")
    print()
    
    # Itérer de 1 à 50 ,51 exclut
    for n in range(1, 51):
        if n % 3 == 0 and n % 5 == 0:
            # Multiple de 3 ET de 5
            print("fizzbuzz")
        elif n % 3 == 0:
            # Multiple de 3 seulement
            print("fizz")
        elif n % 5 == 0:
            # Multiple de 5 seulement
            print("buzz")
        else:
            # Pas un multiple de 3 ou 5
            print(n)


if __name__ == "__main__":
    fizzbuzz_game()

numero = int(input("Digite um número par abrir o cofre: "))

if numero % 2 != 0:
    print("\nCofre bloqueado! O número não é par.")
else:
    print("\nPortal 1 liberado!")
    
    if numero % 3 != 0:
        print("\nCofre bloqueado! O número não é múltiplo de 3.")
    else:
        print("\nPortal 2 liberado!\n")
        
        if 10 <= numero <= 30:
            print("Cofre mágico aberto!\n")
        else:
            print("\nCofre bloqueado! O número não está entre 10 e 30.")
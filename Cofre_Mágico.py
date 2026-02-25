numero = int(input("Digite um número par abrir o cofre: "))

print("\nNúmero sorteado: ", numero)

if numero % 2 == 0:
    print("\nPortal 1 concluído! O número é par.")

    if numero % 3 == 0:
        print("\nPortal 2 concluído! O número é múltiplo de 3.")

        if 10 <= numero <= 30:
            print("\nCofre aberto com sucesso!")
        
        else:
            print("\nCofre bloqueado! O número não está entre 10 e 30.")
    
    else:
        print("\nCofre bloqueado! O número não é múltiplo de 3.")

else:
    print("\nCofre bloqueado! O número não é par.\n")



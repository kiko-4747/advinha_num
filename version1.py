print("=== Version 1.0 === ADIVINHA O NUMERO ===")

min= 1
max= 100
tentativas_max= 10


num_secrt = input("Digite um numero secreto entre 1 e 100: ")

print("\n" * 50)

tentativas= 1

while tentativas <= tentativas_max:
    print("tentativa ", tentativas, " de ", tentativas_max)
    palpite = input("Digite seu palpite: ")
    if palpite == num_secrt:
        print("Parabens! Voce acertou o numero secreto!")
    elif palpite < num_secrt:
        print("O numero secreto e maior que ", palpite)
    else:
        print("O numero secreto e menor que ", palpite)
    tentativas += 1

if tentativas > tentativas_max:
    print("Suas tentativas acabaram! O numero secreto era ", num_secrt)
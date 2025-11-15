print("=== Version 3.0 === ADIVINHA O NUMERO ===")

print("Escolha a dificuldade:")
print("1 - Fácil")
print("2 - Média")
print("3 - Difícil")

dif = input("Escolha (1/2/3): ")

if dif == "1":
    tentativas_max = 10
elif dif == "2":
    tentativas_max = 5
else:
    tentativas_max = 3

num_secrt = input("Digite um numero secreto entre 1 e 100: ")

print("\n" * 50)

tentativas = 1

while tentativas <= tentativas_max:
    print("tentativa", tentativas, "de", tentativas_max)
    palpite = input("Digite seu palpite: ")

    difference = abs(int(num_secrt) - int(palpite))

    if palpite == num_secrt:
        print("Parabéns! Você acertou o número secreto!")
        tentativas = tentativas_max + 1

    else:
        if int(palpite) < int(num_secrt):
            sentido = "maior"
        else:
            sentido = "menor"

        if difference <= 5:
            intensidade = "uma nica"
        elif difference <= 15:
            intensidade = "muito"
        else:
            intensidade = "exageradamente"

        print("O número secreto é", intensidade, sentido, "que", palpite, "\n")
        tentativas += 1

if tentativas > tentativas_max:
    print("Suas tentativas acabaram! O número secreto era", num_secrt)

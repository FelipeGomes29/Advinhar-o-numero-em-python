import random

def getRandomNumber():
    return random.randrange(1, 100)

def giveHint(number, guess):
    if guess == number:
        return "Correto" 
    elif guess > number:
        return "Numero menor" 
    else:
        return "Numero maior" 

def runGuess():
    secretNumber = getRandomNumber()
    tentativas = 0  
    print("Bem-vindo ao jogo de adivinhação!")
    print("Tente adivinhar o número secreto entre 1 e 100.")
    while True:
        try:
            user_guess = int(input("Digite seu palpite: "))
            if not (1 <= user_guess <= 100):
                print("Por favor, digite um número entre 1 e 100.")
                continue
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue
        tentativas += 1
        hint = giveHint(secretNumber, user_guess)
        if hint == "Correto":
            print(f"Parabéns! Você acertou em {tentativas} tentativa(s). O número era {secretNumber}.")
            break
        else:
            print(f"Dica: {hint}")

if __name__ == '__main__':
    runGuess() 
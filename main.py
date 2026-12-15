def fizzbuzz(n):
    for numero in range(1, n + 1):
        if numero % 3 == 0 and numero % 5 == 0:
            print("FizzBuzz")
        elif numero % 3 == 0:
            print("Fizz")
        elif numero % 5 == 0:
            print("Buzz")
        else:
            print(numero)


if __name__ == "__main__":
    try:
        n = int(input("Digite um número inteiro N: "))
        if n < 1:
            print("Digite um número maior ou igual a 1.")
        else:
            fizzbuzz(n)
    except ValueError:
        print("Entrada inválida. Digite um número inteiro.")

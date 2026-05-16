print('Meu nome é Samuel Henrique dos Santos')
# Função para gerar a sequência de Fibonacci
def fibonacci(n):
    fib_sequence = [0, 1]  # Inicializa com os dois primeiros números da sequência

    # Gera a sequência até o n-ésimo termo
    for i in range(2, n):
        next_value = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_value)

    return fib_sequence[:n]

# Solicita o número de termos da sequência
n = int(input("Quantos termos da sequência de Fibonacci deseja gerar? "))

# Gera e exibe a sequência
resultado = fibonacci(n)
print("Sequência de Fibonacci:", resultado)
# Programa simples em Python

# Pedindo o nome do usuário
nome = input("Digite seu nome: ")

# Pedindo uma idade
idade = int(input("Digite sua idade: "))

# Exibindo mensagem
print("\nOlá,", nome, "!")

# Verificando idade
if idade >= 18:
    print("Você é maior de idade.")
else:
    print("Você é menor de idade.")

# Pequeno cálculo
ano_nascimento = 2026 - idade
print("Você nasceu aproximadamente em:", ano_nascimento)
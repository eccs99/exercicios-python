# TODO: 1. Crie um programa que peça nome e idade e exiba uma mensagem personalizada
# TODO: 2. Peça números ao usuário e calcule sua soma
# TODO: 3. Converta uma medida de metros para centímetros
# TODO: 4. Crie uma "receita" que exiba um cardápio bem formatado

nome = input("Digite seu nome: ")
print (f"Olá, {nome}!")

idade = input("Digite sua idade: ")
print (f"Você tem {idade} anos. Tenho certeza de que você nao é tão novo!")

a = input("Digite um número: ")
b = input("Digite outro número: ")
soma = float(a) + float(b)
print (f"A soma dos números é: {soma}")

altura = input("Digite sua altura em metros: ")
altura_cm = float(altura) * 100
print (f"Sua altura em centímetros é: {altura_cm} cm")
print("Cardápio do dia:")
print("1. Pizza - R$ 30,00")
print("2. Hambúrguer - R$ 20,00")
print("3. Salada - R$ 15,00")       

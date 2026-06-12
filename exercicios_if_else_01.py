# TODO: 1. Crie um programa que verifica se um número é positivo, negativo ou zero
# TODO: 2. Faça um programa que descobre se um número é par ou ímpar
# TODO: 3. Crie um programa de cálculo de IMC com categorias (abaixo do peso, normal, sobrepeso, obeso)
# TODO: 4. Faça um programa que classifica uma pessoa como adulto, jovem ou criança

a = 8000 

if a > 0:
    print("Positivo")
elif a < 0:
    print("Negativo")
else:
    print("Zero")

b = 41354687321598754651
if b % 2 == 0:
    print("Par")    
else:    print("Ímpar")


peso = 64
altura = 1.76
imc = peso / (altura ** 2)
if imc < 98:
    print("Abaixo do peso")
elif imc < 25:
    print("Normal")
elif imc < 30:
    print("Sobrepeso") 
else:    print("Obeso")


idade = 26
if idade < 12:
    print("Criança")
elif idade < 18:
    print("Jovem")
else:
    print("Adulto")





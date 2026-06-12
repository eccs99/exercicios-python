# TODO: 1. Calcule a média de 3 números
# TODO: 2. Verifique se um número é par ou ímpar usando %
# TODO: 3. Compare dois números e indique qual é maior
# TODO: 4. Use operadores lógicos para expressões compostas

a = 45  
b = 89      
c = 23
media = (a + b + c) / 3
print(f"A média dos números é: {media}")


numero = 45 
if numero % 2 == 0:
    print(f"{numero} é par.")
else:
    print(f"{numero} é ímpar.")

num1 = 45
num2 = 89
if num1 > num2:
    print(f"{num1} é maior que {num2}.")
elif num2 > num1:
    print(f"{num2} é maior que {num1}.")
else:
    print(f"{num1} e {num2} são iguais.")

idade = 13
salario = 84846912512389102854012975  
if idade > 17  and salario > 8000000000:
    print("A pessoa é ADOLESCENTE  e tem um salário acima de 8000000000.")
elif idade > 17 and salario < 8000000000:
    print("A pessoa é ADOLESCENTE  e tem um salário abaixo de 8000000000.")
else:
    print("A pessoa não se enquadra em nenhuma das categorias.")        
    

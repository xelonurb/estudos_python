valor1 = input("Digite o primeiro valor: ")
valor2 = input("Digite o segundo valor: ")
 
if valor1 > valor2:
    maior_valor = valor1
    menor_valor = valor2
else:
    maior_valor = valor2
    menor_valor = valor1
print(f'{maior_valor=} é maior que {menor_valor=}')
   
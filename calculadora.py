while True:
    numero1 = (input("digite o primeiro numero: "))
    numero2 = (input("digite o segundo numero: "))
    operador = input('Digite o operador [+ - * /]: ')
    operadores = '+ - * /'
    if operador not in operadores:
        print('um ou ambos operadores invalidos')
        continue

    numero1_float = 0
    numero2_float = 0
    try:
        numero1_float = float (numero1)
        numero2_float = float(numero2)
    except ValueError:
        print('digite valores validos')
        continue
    if operador == '+':
        print(f'o resultado de {numero1_float:.3f} {operador} {numero2_float:.3f} é: {numero1_float + numero2_float:.3f}')
    elif operador == '-':
        print(f'o resultado de {numero1_float:.3f} {operador} {numero2_float:.3f} é: {numero1_float - numero2_float:.3f}')
    elif operador == '*':
        print(f'o resultado de {numero1_float:.3f} {operador} {numero2_float:.3f} é: {numero1_float * numero2_float:.3f}')
    elif operador == '/':
        try:
            print(f'o resultado de {numero1_float:.3f} {operador} {numero2_float:.3f} é: {numero1_float / numero2_float:.3f}')
        except ZeroDivisionError:
            print('nao é possivelv realizar divisao por 0')
    sair = input('deseja sair? digite [s]').lower().startswith('s')
    if sair:
        break
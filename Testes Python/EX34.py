salario = float(input('Digite seu salario:R$ '))

if salario >= 1250:
    aumento = salario * 0.10
    salariofinal = salario + aumento

else:
    aumento = salario * 0.15
    salariofinal = salario + aumento
print('Você recebeu R${} de aumento e passará a receber R${}'.format(aumento, salariofinal))
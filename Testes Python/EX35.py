#Desenvolva um programa que leia tres retas e diga se elas podem formar ou não um triangulo

r1 = float(input('Digite o comprimento de uma reta: '))
r2 = float(input('Digite o comprimento de outra reta: '))
r3 = float(input('Digite o comprimento de outra reta: '))

if r1 + r2 > r3 and r1 + r3 > r2 and r2 + r3 > r1:
    print('As retas formam um \033[32mtriângulo')
else:
    print('As retas não podem formar um triângulo')
    
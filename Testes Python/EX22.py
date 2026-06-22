nome = input("Digite seu nome: ").strip()

print("Seu nome em maiusculo é {}".format(nome.upper()))
print("Seu nome em minusculo é {}".format(nome.lower()))

comprimento = nome.split()
comp = ''.join(comprimento)
print("O comprimento do seu nome é {} letras".format(len(comp)))

prim = nome.split()
print("O primeiro nome tem {} letras".format(len(prim[0])))
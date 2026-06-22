dias = input("Quantos dias foi alugado?")
km = input("Quantos km foram rodados?")

valor = (int(dias)*60 + int(km)*0.15)

print(f"O valor a ser pago é: RS{valor}")
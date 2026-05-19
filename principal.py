numero = int (input("Digite um numero inteiro positivo: "))
if numero % 2 == 0:
    resultado = numero ** 2 # quadrado
else:
    resultado = numero ** 3 # cubo
print (f"resultado igual a: {resultado:.2f}.")

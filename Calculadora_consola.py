"""
👉 Construir un programa que:

Pida 2 números.

Pida una operación (+, -, *, /).

Ejecute la operación y muestre el resultado.

Pregunte si quieres continuar o salir.
"""

num1="" 
num2="" 
operacion= ""
while operacion!= "salir":
    num1=int(input("Ingrese el primer numero: "))
    num2=int(input("ingrese el segundo numero: "))
    operacion=input("Ingrese que operacion desea realizar:  (+)(*)(-)(/)")
    if operacion == "+":
        print("Resultado:",num1+num2)
    elif operacion == "-":
        print("Resultado:",num1-num2)
    elif operacion == "*":
        print("Resultado:",num1*num2)
    elif operacion == "/":
        print("Resultado:",num1/num2)
    else:
        print("Accion no valida!!!")
    operacion=input("Desea seguir ocupando la calculadora? ingrese salir para terminar si no solo aprete enter")

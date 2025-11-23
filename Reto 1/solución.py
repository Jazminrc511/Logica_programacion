#Función donde se realiza la lógica
def fizzbuzz():
# Se hace un ciclo que recorre los números del 1 al 100, se coloca 101 porque el rango no incluye el último número
    for i in range (1,101):
# Se evalúa si el número es divisible entre 3 y 5, con el operador módulo (%) y se imprime "FizzBuzz" si es verdadero
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
# se usa un elif para evaluar si el número es divisible entre 3, imprimiendo "Fizz"
        elif i % 3 == 0:
            print("Fizz")
# se usa otro elif para evaluar si el número es divisible entre 5, imprimiendo "Buzz"
        elif i % 5 == 0:
            print("Buzz")
# Si ninguna de las condiciones anteriores se cumple, se imprime el número
        else:
            print(i)

# Llamada a la función

fizzbuzz()








# Estructuras de Control - Permite controlar el flujo del programa - Estructurar nuestro codigo
# Hoy: Bucles y estructuras repetitivas

# BUCLES

    # While

condicion = True
while condicion:
    print("Hola :)")
    condicion = False

numero = 1
while numero != 0:       # !=  significa 'diferente'
    numero = int(input("Escribe un Numero -> "))

while True:
    eleccion = int(input("Selecciona entre 1, 2 y 3 -> "))
    if eleccion == 1:
        print("Elegiste 1")
        break                                                  #break -> Terminar bucle
    elif eleccion == 2:
        print("Elegiste 2")
        break
    elif eleccion == 3:
        print("Elegiste 3")
        break
    else:
        print("Elige solo entre 1, 2 y 3")
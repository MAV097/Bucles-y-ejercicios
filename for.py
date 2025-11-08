# BUCLES

    # For

animales = ["Gato", "Perro", "Tiburon", "Guacamaya", "Rana"]              # Lista

for animal in animales:
    if animal == "Rana":
        continue                                                          # Continue -> Saltar la iteracion
    print(animal)

for num in range(5):                                                      # Devolver un objeto iterable - 
    print(num)

numeroparamultiplicar = int(input("Ingresa un Numero para Multiplicar -> "))
hastaquenumeromultiplicar = int(input("Hasta que numero desea la tabla -> "))

for i in range(1, hastaquenumeromultiplicar + 1):
    print(f"{numeroparamultiplicar} X {i} = {numeroparamultiplicar*i}")   #f - permite poner variables
    
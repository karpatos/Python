# Introduce datos del cliente

nombre = input("¿Como te llamas?: ")
apellido = input("¿Cual es tu apellido?: ")
edad = int(input("¿Cuantos años tenes?: "))
email = input("Introduce tu email: ")

# Valida los datos
print("Cliente 1")
if edad >= 18:
    print("Nombre completo:", nombre, apellido)
    print("Edad:", edad, "años")
    print("Correo electrónico:", email)


else:
    print("ERROR!")
print("-------------------------------")
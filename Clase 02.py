# Introduce datos del cliente

nombre = input("Introduce tu nombre: ")
apellido = input("Introduce tu apellido: ")
edad = int(input("Introduce tu edad: "))
email = input("Introduce tu email: ")

# Mostramos los datos de forma organizada

print("\n--- Tarjeta de Presentación ---")
print("Nombre completo:", nombre, apellido)
print("Edad:", edad, "años")
print("Correo electrónico:", email)
print("-------------------------------")
# entradas del sistema
nombre_usuario = ""
correo_usuario = ""
contrasena_usuario = ""
ciudad_usuario = ""
edad_usuario = 0

CORREO_BD = "admin@basededatos.com"
CONTRASENA_BD = "BdSegura123"

nombre=input("Ingrese su nombre de usuario: ")
correo=input("Ingrese su correo electrónico: ")
contrasena=input("Ingrese su contraseña: ")
ciudad=input("Ingrese su ciudad de residencia: ")
edad=int(input("Ingrese su edad: "))

# condición múltiple: validar que todos los datos estén completos y que la edad sea mayor o igual a 18
if nombre != "" and correo != "" and contrasena != "" and edad >= 18:
    print("Datos ingresados correctamente. Puedes continuar.")
else:
    print("Revise sus datos: nombre, correo, contraseña y edad son requeridos y debe ser mayor de edad.")

if correo == CORREO_BD and contrasena == CONTRASENA_BD:
    print("¡Bienvenido, " + nombre + "!")
else:
    print("Correo o contraseña incorrectos. Por favor, inténtelo de nuevo.")

# proceso de validación de datos
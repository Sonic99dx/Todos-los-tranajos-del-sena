print("Esto es un cajero el cual se podra utilizar con una sola cuenta ya que no esta habilitado para ser mulyi cuenta gracias por su atencion, prosigamos")
contraseña=input("Ingresa la contraseña: ").lower()
contraseñacr=("python32")
while contraseña != contraseñacr:
    contraseña=input("Ingresa la contraseña: ")
    if contraseña in contraseñacr:
        print("Contraseña correcta")
    else:
        print("Contraseña incorrecta")



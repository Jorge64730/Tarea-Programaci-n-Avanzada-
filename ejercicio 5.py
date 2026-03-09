def validar_datos(nombre, edad, correo):
    if len(nombre) < 3:
        print("Error: El nombre debe tener al menos 3 caracteres.")
        return False
        
    if edad < 0 or edad > 120:
        print("Error: La edad debe estar entre 0 y 120.")
        return False
        
    if "@" not in correo or not (".com" in correo or "edu.co" in correo):
        print("Error: El correo debe contener '@', y además '.com' o 'edu.co'.")
        return False
        
    return True

def main():
    lista_registros = []
    
    print("--- REGISTRO DE USUARIO ---")
    
    while True:
        nombre = input("Ingrese el nombre: ")
        
        try:
            edad = int(input("Ingrese la edad: "))
        except ValueError:
            print("Error: Por favor ingrese un número entero para la edad.\n")
            continue 
            
        correo = input("Ingrese el correo electrónico: ")
        
        if validar_datos(nombre, edad, correo):
            
            lista_registros.append({"nombre": nombre, "edad": edad, "correo": correo})
            print("\n¡Datos ingresados y validados correctamente!")
            break
        else:
            
            print("\nPor favor, intente ingresar los datos nuevamente.\n")

  
    print("Información almacenada en la lista:")
    print(lista_registros)

if __name__ == "__main__":
    main()
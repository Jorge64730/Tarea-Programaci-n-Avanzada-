def es_primo(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def calcular_factorial(n):
    if n < 0:
        return -1, "" 
    if n == 0:
        return 1, "1"
        
    factorial = 1
    pasos = []
    for i in range(n, 0, -1):
        factorial *= i
        pasos.append(str(i))
        
    proceso = " x ".join(pasos)
    return factorial, proceso

def contar_vocales(texto):
    texto = texto.lower()
    conteos = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}
    for letra in texto:
        if letra in conteos:
            conteos[letra] += 1
    return conteos

def main():
    while True:
        print("\n--- MENÚ DE OPERACIONES ---")
        print("1. Determinar si un número es primo")
        print("2. Calcular factorial")
        print("3. Contar vocales en un texto")
        print("4. Salir")
        
        opcion = input("Seleccione una opción (1, 2, 3 o 4): ")
        
        if opcion == '1':
            num = int(input("Ingrese un número entero: "))
            if es_primo(num):
                print(f"El número {num} es primo.")
            else:
                print(f"El número {num} no es primo.")
                
        elif opcion == '2':
            num = int(input("Ingrese un número entero para calcular su factorial: "))
            resultado, proceso = calcular_factorial(num)
            
            if resultado != -1:
                print(f"El factorial de {num} es:\n{proceso} = {resultado}")
            else:
                print("El factorial no está definido para números negativos.")
                
        elif opcion == '3':
            texto = input("Ingrese un texto: ")
            resultado = contar_vocales(texto)
            print("Conteo de vocales:")
            for vocal, cantidad in resultado.items():
                print(f"Vocal '{vocal}': {cantidad}")
                
        elif opcion == '4':
            print("Saliendo del programa. ¡Hasta luego!")
            break 
            
        else:
           
            print("Opción no válida. Por favor, intente de nuevo indicando un número del 1 al 4.")

if __name__ == "__main__":
    main()
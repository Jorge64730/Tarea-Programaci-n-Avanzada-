def main():
    numero_1 = int(input("Ingrese el primer número (inicio de la serie Fibonacci): "))
    numero_2 = int(input("Ingrese el segundo número (cantidad de iteraciones/límite): "))

    if numero_2 < 0:
        print("Error: El límite de iteraciones no puede ser negativo.")
        return 

    lista_fibonacci = []  
    
    a = 0
    b = 1
    
    while a < numero_1:
        siguiente = a + b
        a = b
        b = siguiente

    for _ in range(numero_2):
        lista_fibonacci.append(a)
        siguiente = a + b
        a = b
        b = siguiente
    
    print("\n--- Resultados ---")
    print(f"La lista completa generada: {lista_fibonacci}")
    print(f"Cuántos términos se generaron: {len(lista_fibonacci)}")
    
    if lista_fibonacci: 
        print(f"El último valor incluido: {lista_fibonacci[-1]}")
    else:
        print("El último valor incluido: Ninguno")

if __name__ == "__main__":
    main()
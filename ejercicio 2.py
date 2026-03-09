def main():
    entrada = input("Ingrese el valor monetario: ")
    
    entrada_limpia = entrada.replace(".", "")
    valor_base = float(entrada_limpia)

    # Impuesto del 19%
    impuesto = valor_base * 0.19
    
    if valor_base >= 200000:
        descuento = valor_base * 0.10
    else:
        descuento = 0.0

    total_final = valor_base + impuesto - descuento

    print(f"Valor base: ${valor_base:,.2f}")
    print(f"Impuesto (19%): ${impuesto:,.2f}")
    print(f"Descuento: ${descuento:,.2f}")
    print(f"Total final: ${total_final:,.2f}")

if __name__ == "__main__":
    main()
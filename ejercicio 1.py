def main():
    estudiantes = [
        {
            "nombre": "Carlos",
            "edad": 21,
            "estado": "activo",
            "materias": ["Matematicas", "Programacion", "Bases de Datos"],
            "notas": {
                "Matematicas": 3.5,
                "Programacion": 4.8,
                "Bases de Datos": 2.5
            }
        },
        {
            "nombre": "Ana",
            "edad": 20,
            "estado": "activo",
            "materias": ["Redes", "Fisica"], # La falla es apropicito para demostrar que el codigo funciona correctamente
            "notas": {
                "Redes": 4.0,
                "Fisica": 3.8
            }
        },
        {
            "nombre": "Luis",
            "edad": 22,
            "estado": "Activo",
            "materias": ["Logica", "Calculo", "Estadistica"],
            "notas": {
                "Logica": 2.3, 
                "Calculo": 3.0,
                "Estadistica": 4.0
            }
        },

        {
            "nombre": "Saith",
            "edad": 20,
            "estado": "Activo",
            "materias": ["Introducción", "Algebra", "Estadistica"],
            "notas": {
                "Introducción": 5.0, 
                "Algebra": 1.3,
                "Estadistica": 4.6
            }
        }

    ]

    for estudiante in estudiantes:
        print(f"\n--- Evaluando a {estudiante['nombre']} ---")
        
        materias = estudiante["materias"]
        notas = estudiante["notas"]

        if len(materias) < 3:
            print("Error: El estudiante no tiene el mínimo de 3 materias registradas.")
            continue 

        
        notas_validas = True
        for materia, nota in notas.items():
            if nota < 0.0 or nota > 5.0:
                print(f"Error: La nota de {materia} ({nota}) no está en el rango válido (0.0 - 5.0).")
                notas_validas = False
                break 
        
        if not notas_validas:
            continue 

        
        promedio = sum(notas.values()) / len(notas)
        materia_mejor_nota = max(notas, key=notas.get)
        materia_peor_nota = min(notas, key=notas.get)
        aprueba = promedio >= 3.0

        
        print(f"Promedio general: {promedio:.2f}")
        print(f"Mejor materia: {materia_mejor_nota} ({notas[materia_mejor_nota]})")
        print(f"Peor materia: {materia_peor_nota} ({notas[materia_peor_nota]})")
        print(f"Estado: {'Aprobado' if aprueba else 'Reprobado'}")

if __name__ == "__main__":
    main()
def registrar_alumno(**datos):
    print("\n--- DATOS DEL ALUMNO ---")

    for clave, valor in datos.items():
        print(f"{clave}: {valor}")


registrar_alumno(
    nombre="Carlos",
    edad=20,
    carrera="Ingeniería en Sistemas",
    semestre=4
)

registrar_alumno(
    nombre="María",
    edad=21,
    carrera="Ingeniería Industrial",
    semestre=6,
    promedio=92.5,
    correo="maria@correo.com"
)
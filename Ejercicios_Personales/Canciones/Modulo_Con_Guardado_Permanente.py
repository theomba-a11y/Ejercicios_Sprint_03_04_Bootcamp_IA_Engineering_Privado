

# SIGUIENTE NIVEL: TU CODIGO INDESTRUCTIBLE CON GUARDADO PERMANENTE.
# Para lograr que los datos no se borren al apagar el programa, usaremos la instrucción with open()
# de Python [2.3]. Esta instrucción le ordena al sistema operativo crear o abrir un archivo físico.
# Además, usaremos el modo "a" (de append, que significa "añadir"). De este modo, cada vez que uses el
# programa, la nueva canción se escribirá al final del archivo sin borrar las anteriores [2.3].


# =====================================================================================
#  TU FUNCIÓN REUTILIZABLE: El escudo numérico automatizado
# =====================================================================================
def pedir_numero_seguro(pregunta_para_el_usuario):  # <-- Corregido: Nombre limpio y ordenado
    while True:
        try:
            return int(input(pregunta_para_el_usuario))  # <-- Corregido: Coincide exactamente con la variable de arriba
        except ValueError:
            print("X Entrada inválida. Introduce un número entero estrictamente.\n")

# =====================================================================================
# PROGRAMA PRINCIPAL: Recolectando los datos del usuario en vivo
# =====================================================================================
titulo = input("1. Introduce el nombre de la canción: ")
artista = input("2. ¿Quién es el artista o banda?: ")
genero = input("3. ¿De qué género musical es?: ")

# HUMANO:
reproducciones = pedir_numero_seguro("4. ¿Cuántas reproducciones tiene actualmente?: ")
año_lanzamiento = pedir_numero_seguro("5. ¿En qué año se lanzó la canción?: ")

# ====================================================================================
#  NUEVO NIVEL 3: GUARDADO PERMANENTE EN EL DISCO DURO
# ====================================================================================
# HUMANO: Abre (o crea si no existe) un archivo llamado 'historial_canciones.txt'.
# El modo "a" significa 'añadir' (escribe al final del archivo sin borrar lo de antes).
with open("historial_canciones.txt", "a", encoding="utf-8") as archivo:
    archivo.write(f"{titulo},{artista},{genero},{reproducciones},{año_lanzamiento}\n")


# ====================================================================================
# REPORTE FINAL EN PANTALLA
# ====================================================================================
print("\n--- GENERAR REPORTE PREMIUM ---")
print(f"La canción '{titulo}' ({año_lanzamiento}) es un tema de {genero} creado por {artista}.")
print(f"Registra {reproducciones} reproducciones totales.")
print("¡Datos guardados con éxito en 'historial_canciones.txt'!")

if reproducciones > 10000:
    print("¡Felicidades! Esta canción es un auténtico HIT musical mundial. ")
else:
    print("La canción va por muy buen camino, ¡sigue promocionándola!")

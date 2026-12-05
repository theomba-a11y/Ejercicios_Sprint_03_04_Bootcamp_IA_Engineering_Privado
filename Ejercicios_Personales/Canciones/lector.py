

# EL SIGUIENTE PASO DEL NIVEL 3: EL PROGRAMA QUE LEE TU HISTORIAL
# Ya aprendimos a guardar los datos en el disco duro. Ahora, aprendenderemos
# el "subprograma" inverso: el que abre el archivo y lee todo lo que has acumulado.
# Creamos un archivo de Python nuevo (llamalo por ejemplo lector.py) en la misma carpeta:
# EJEMPLO:

# ===================================================================================
# PROGRAMA LECTOR: Recuperando tu bibliteca musical desde el disco duro
# ==================================================================================
print ("--- TU BIBLIOTECA DE CANCIOES GUARDADAS ---")

try:
    # HUMANO: Abre el archivo en modo lectura ("r" de read)
    with open("historial_canciones.txt", "r", encoding="utf-8") as archivo:

        # HUMANO: Revisa el archivo renglon por renglon
        for linea in archivo:

            # HUMANO: Limpia los saltos de linea y desarma la fila donde encuentre comas.
            titulo, artista, genero, repros, año = linea.strip() .split(",")

            #HUMANO: Muestra la informacion limpia y ordenada para el usuario
            print(f" 🎵 {titulo} | 🎤 {artista} | 📀 {genero} | 📈 {repros} vistas | 📅 {año}")

except FileNotFoundError:
    # HUMANO: Si ejecutas este lector antes de haber guardado alguna cancion,
    # el sistema te avisara en lugar de romperse.
    print("X Aun no existe el archivo 'historial_canciones.txt'. Guarda una cancion primero")

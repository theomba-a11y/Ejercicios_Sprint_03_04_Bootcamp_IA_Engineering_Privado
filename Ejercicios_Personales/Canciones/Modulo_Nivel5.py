# =====================================================================================
# SIMULACIÓN NIVEL 4 y 5 COMBINADOS: Ecosistema de Agentes Inteligentes Autónomos
# =====================================================================================

print("🧠 [AGENTE ULPIANO-MUSIC] Inicializando redes neuronales cognitivas...")
print("Reading 'historial_canciones.txt' para analizar tu catálogo...\n")

total_reproducciones = 0
canciones_analizadas = 0
cancion_mas_escuchada = ""
max_repros = 0

try:
    # HUMANO: El agente abre de forma autónoma tu base de datos local
    with open("historial_canciones.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            # Desarmamos los datos de cada renglón separando por las comas
            partes = linea.strip().split(",")

            # HUMANO: Nos aseguramos de que la línea tenga los 5 datos guardados para no rompernos
            if len(partes) >= 5:
                titulo = partes[0].strip()       # CORREGIDO: Tomamos el primer elemento (Título)
                repros = int(partes[3].strip())  # CORREGIDO: Tomamos el cuarto elemento (Reproducciones) como número

                # El agente hace cálculos exactos en su memoria
                total_reproducciones += repros
                canciones_analizadas += 1

                # El agente evalúa cuál es el mayor éxito actual
                if repros > max_repros:
                    max_repros = repros
                    cancion_mas_escuchada = titulo

    # =====================================================================================
    # EL VEREDICTO DEL AGENTE (Razonamiento real en base a tus datos acumulados)
    # =====================================================================================
    print("--- INFORME COGNITIVO DEL AGENTE IA ---")
    print(f"📊 Estado del catálogo: He analizado {canciones_analizadas} registros en tu historial.")
    print(f"📈 Impacto global: Acumulas un total de {total_reproducciones} reproducciones combinadas.")
    print(f"👑 Pista Corona: Tu mayor éxito actual en el mercado es '{cancion_mas_escuchada}' con {max_repros} vistas.")

    print("\n💡 [RECOMENDACIÓN DE LA IA]:")
    # HUMANO: Ahora que los números sumarán bien, el agente cambiará su forma de pensar si pasas los 100M
    if total_reproducciones > 100000000:
        print("🔥 Tu biblioteca ha alcanzado un estatus de 'Multi-Platino'. El agente detecta una fuerte tendencia hacia el Pop clásico. Te sugiero que orientes tus próximos agentes de marketing a campañas de nostalgia de los años 2000.")
    else:
        print("🚀 El catálogo está en fase de crecimiento exponencial. Te recomiendo priorizar la distribución automatizada en plataformas de streaming emergentes.")

except FileNotFoundError:
    print("❌ El agente no pudo encontrar el archivo 'historial_canciones.txt'.")

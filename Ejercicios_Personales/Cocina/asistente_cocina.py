# =====================================================================================
# PROYECTO 2: ASISTENTE DE COCINA INTELIGENTE (CON TU MODELO GEMMA3)
# =====================================================================================

# HUMANO: Importamos la librería de Ollama instalada en tu Linux
import ollama

# =====================================================================================
# TU FUNCIÓN REUTILIZABLE: El validador de ingredientes seguro
# =====================================================================================
def pedir_ingrediente(numero_pregunta):
    while True:
        ingrediente = input(f"Ingrediente {numero_pregunta}: ").strip()

        if not ingrediente:
            print("❌ No puedes dejar el ingrediente en blanco. Inténtalo de nuevo.\n")
        elif ingrediente.isdigit():
            print("❌ Un ingrediente debe ser un texto, no un número entero. Inténtalo de nuevo.\n")
        else:
            return ingrediente.lower()

# =====================================================================================
# PROGRAMA PRINCIPAL: Recolección de datos en vivo
# =====================================================================================
print("👩‍🍳 --- BIENVENIDO AL ASISTENTE DE COCINA ANTI-DESPERDICIO ---")
print("Dime qué 3 ingredientes tienes en el refrigerador y tu Gemma3 creará una receta.\n")

ingrediente1 = pedir_ingrediente(1)
ingrediente2 = pedir_ingrediente(2)
ingrediente3 = pedir_ingrediente(3)

mis_ingredientes = f"{ingrediente1}, {ingrediente2} y {ingrediente3}"

# =====================================================================================
# CONEXIÓN CON TU LLM LOCAL GEMMA3
# =====================================================================================
print(f"\n🍳 Armando el prompt y enviando ingredientes a tu modelo local...")
print("🤖 [GEMMA3:4B]: Generando receta creativa paso a paso, por favor espera...")

prompt_chef = (
    f"Eres un chef estrella de cocina. Crea una receta rápida, sabrosa y casera "
    f"usando obligatoriamente estos tres ingredientes: {mis_ingredientes}. "
    f"Ponle un título creativo a la receta. Explica los ingredientes adicionales básicos "
    f"(como sal, aceite o agua) y detalla los pasos de preparación de forma clara."
)

try:
    # HUMANO: Llamamos a Ollama apuntando directamente al modelo que tienes instalado
    respuesta_ia = ollama.generate(
        model="gemma3:4b", # <-- Modificado para usar tu modelo exacto
        prompt=prompt_chef
    )

    # =====================================================================================
    # SALIDA FINAL POR PANTALLA
    # =====================================================================================
    print("\n=======================================================================")
    print("👨‍🍳 MENÚ PROPUESTO POR TU GEMMA3 LOCAL:")
    print("=======================================================================")
    print(respuesta_ia['response'])
    print("=======================================================================")

except Exception as e:
    print("\n❌ Error del sistema: No se pudo conectar con Ollama.")
    print("Asegúrate de que el servicio de Ollama esté activo en tu ThinkPad.")

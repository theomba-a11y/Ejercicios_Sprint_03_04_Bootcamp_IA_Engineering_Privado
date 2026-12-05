# Cocina

Asistente de terminal que pide tres ingredientes, comprueba que no estén vacíos ni sean números enteros y solicita una receta al modelo local `gemma3:4b` mediante Ollama.

## Qué se practica

- Entrada por teclado, cadenas y validación con `while`.
- Funciones reutilizables y construcción de una petición con los ingredientes.
- Llamada a un modelo local y manejo básico de errores.

## Requisitos y ejecución

Necesitas Python 3.12, Ollama instalado y en ejecución, y el modelo `gemma3:4b` disponible en Ollama. El paquete Python se instala con el archivo de dependencias de esta carpeta.

Desde la raíz del repositorio, con tu entorno virtual activado:

```bash
cd Ejercicios_Personales/Cocina
python -m pip install -r requirements.txt
python asistente_cocina.py
```

Introduce, por ejemplo, `tomate`, `arroz` y `huevo`. El programa mostrará la receta que devuelva el modelo.

## Estado y límites

La validación de entradas y la construcción de la petición se han comprobado con una respuesta simulada de Ollama. La generación real depende del servicio y del modelo instalados en el equipo y no se ha verificado en esta revisión.

La validación es básica: rechaza entradas vacías y números enteros, pero no comprueba que cada texto sea realmente un ingrediente. El mensaje de error es general y no distingue todos los posibles fallos del servicio.

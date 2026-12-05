# Canciones

Pequeña biblioteca musical por terminal: registrar canciones, leer el historial y obtener un resumen de reproducciones.

## Archivos

| Archivo | Para qué sirve |
| --- | --- |
| `Modulo_Con_Guardado_Permanente.py` | Pide título, artista, género, reproducciones y año; añade el registro al historial. |
| `lector.py` | Muestra las canciones guardadas. |
| `Modulo_Nivel5.py` | Suma las reproducciones, busca la canción con más reproducciones y muestra una recomendación mediante reglas fijas. |
| `historial_canciones.ejemplo.txt` | Dos registros ficticios para probar la lectura y el análisis. |

El analizador conserva los mensajes de su simulación de agente. Su funcionamiento consiste en cálculos y condiciones locales: no consulta plataformas musicales ni utiliza un modelo de lenguaje.

## Ejecución

Solo necesita Python; no requiere paquetes adicionales. Desde la raíz del repositorio:

```bash
cd Ejercicios_Personales/Canciones
python Modulo_Con_Guardado_Permanente.py
python lector.py
python Modulo_Nivel5.py
```

Ejecuta los scripts desde esta carpeta para que compartan el archivo `historial_canciones.txt`. Puedes registrar varias canciones ejecutando de nuevo el primer script.

Para probar directamente los dos últimos scripts, copia `historial_canciones.ejemplo.txt` con el nombre `historial_canciones.txt` si todavía no tienes historial. El archivo de trabajo queda excluido de Git; el ejemplo sí se incluye.

## Estado y límites

Se han comprobado el guardado, la lectura y el análisis con registros válidos. El archivo utiliza cinco campos separados por comas. En esta versión, los títulos, artistas y géneros deben escribirse sin comas; el lector falla si hay campos adicionales o registros mal formados.

El guardado comprueba que reproducciones y año sean enteros, pero todavía no valida sus rangos. El analizador falla si encuentra reproducciones no numéricas. Son mejoras pendientes para una siguiente versión.

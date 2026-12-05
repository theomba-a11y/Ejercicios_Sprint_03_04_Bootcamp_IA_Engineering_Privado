# Ejercicios del Bootcamp de IA Engineering

Ejercicios del curso de The Bridge, con enunciados, respuestas y explicaciones en notebooks de Jupyter. Se conservan las atribuciones del material original.

Las entregas de los sprints 1 a 4 incluyen **135 ejercicios en 28 notebooks**. Son selecciones parciales: 30 ejercicios terminados se conservan en local para entregas posteriores.

## Contenido por sprint

| Sprint | Ejercicios incluidos | Notebooks | Reservados |
| --- | ---: | ---: | ---: |
| [01: fundamentos de Python](01_Python_IA_Generativa/Sprint_01/README.md) | 32 | 9 | 6 |
| [02: colecciones, funciones y objetos](01_Python_IA_Generativa/Sprint_02/README.md) | 38 | 7 | 6 |
| [03: módulos, NumPy y pandas](02_Herramientas_Avanzadas/Sprint_03/README.md) | 38 | 6 | 9 |
| [04: HTTP, APIs y modelos generativos](02_Herramientas_Avanzadas/Sprint_04/README.md) | 27 | 6 | 9 |
| **Total** | **135** | **28** | **30** |

En los sprints 3 y 4 se conserva la numeración original y se omiten los apartados reservados. Los índices muestran qué ejercicios quedan para futuras entregas. El historial conserva las fechas reales de publicación.

## Cómo revisar los notebooks

1. Abre el índice del sprint y selecciona un archivo `.ipynb` para leerlo en GitHub.
2. Para ejecutarlo, descarga o clona el repositorio y utiliza Python 3.12 en VS Code con Jupyter o en Jupyter Notebook.
3. Instala las dependencias de `requirements.txt` en un entorno virtual y selecciona ese entorno como kernel.
4. Ejecuta las celdas en orden. Los ejemplos con `input()` pedirán datos. Las imágenes locales necesarias conservan sus rutas relativas.

Los notebooks de los sprints 1 y 2 se incluyen completos en su selección; los de los sprints 3 y 4 contienen únicamente los apartados elegidos para esta entrega. Las salidas y contadores de ejecución se han limpiado en estas copias; los resultados se generan al ejecutarlas. Las versiones verificadas con sus ejecuciones se conservan en local.

Los sprints 1 y 2 no necesitan claves de API. En el sprint 3, Euro2012 descarga un CSV público; los demás datos necesarios están incluidos. En el sprint 4, los ejercicios HTTP necesitan conexión para consultar los servicios, y las llamadas reales a Gemini requieren `GEMINI_API_KEY` y un modelo disponible configurado mediante `GEMINI_MODEL`. Consulta `.env.example`; no guardes claves dentro de los notebooks ni las publiques. Las alternativas locales y simulaciones están identificadas en el código.

## Registro de entregas

Consulta [ENTREGAS.md](ENTREGAS.md) para distinguir esta tanda del material reservado. Repositorio: [Ejercicios_Sprint_Bootcamp_IA_Engineering](https://github.com/theomba-a11y/Ejercicios_Sprint_Bootcamp_IA_Engineering).

## Ejercicios personales

En [Ejercicios_Personales](Ejercicios_Personales/README.md) están los proyectos de [Cocina](Ejercicios_Personales/Cocina/README.md) y [Canciones](Ejercicios_Personales/Canciones/README.md), con instrucciones de ejecución. Se mantienen aparte del recuento de ejercicios de los sprints.

## Prácticas de Git

En [Practicas_Git](Practicas_Git/README.md) se reúnen los primeros ejercicios de `MI_PRIMER_GIT`, `mi-proyecto` y `TallerGit`, con sus versiones y referencias de origen.

# Analizador de Logs y Manejo de Excepciones en Python

**Universidad Francisco Gavidia**  
**Facultad de Arte y Diseño**  
**Autor:** Alfredo Javier Mejia Cardoza  

## 1. Introducción y Objetivo
Este proyecto consiste en una herramienta de línea de comandos construida enteramente en Python para procesar, validar y extraer métricas de archivos de texto que simulan registros de eventos (logs). El objetivo principal es asegurar la integridad de los datos mediante la lectura exhaustiva del archivo, garantizando que cada registro cumpla con un formato estricto de fecha, hora y nivel de severidad antes de ser contabilizado.

## 2. Decisiones de Arquitectura y Lógica
Como creador y autor único de esta solución, implementé decisiones de diseño enfocadas en mantener el código limpio, escalable y puramente funcional:

* **Estructura de Datos (Diccionarios):** Se utilizó un diccionario (`resumen = {'INFO': 0, 'WARNING': 0, 'ERROR': 0, 'INVALIDAS': 0}`) para gestionar los contadores en lugar de utilizar variables individuales dispersas. Esta arquitectura de software permite que el sistema sea escalable; si en el futuro se requieren nuevos niveles de severidad, la estructura los asimilará sin necesidad de reescribir la lógica de conteo.
* **Reglas de Validación Rigurosas:** Definí mediante Expresiones Regulares (Regex) que cualquier desviación del estándar `[YYYY-MM-DD HH:MM:SS] SEVERIDAD - Mensaje` (incluyendo falta de corchetes, fechas incompletas o niveles de severidad no autorizados) sea catalogada inmediatamente como una línea inválida, asegurando un control de calidad total sobre la información procesada.

## 3. Desarrollo Guiado por IA y Resolución de Problemas
Durante el proceso de desarrollo, utilicé asistencia de inteligencia artificial (bajo el enfoque de Vibecoding) como mentoría para la construcción del patrón base de la Expresión Regular. 

**Resolución de fallos:** Durante la fase de pruebas, identifiqué un fallo en la lógica sugerida por la IA: el código inicial no contemplaba el manejo de líneas completamente vacías o saltos de línea finales en el documento de texto, lo cual corrompía la ejecución y generaba falsos positivos en el conteo de líneas inválidas. Para solucionar esta deficiencia estructural, diseñé e implementé un bloque de saneamiento de datos (`if not linea_limpia: continue`). Esta intervención manual fuerza al programa a limpiar y omitir espacios vacíos antes de que lleguen al motor de evaluación, estabilizando por completo el analizador.

## 4. Conclusión
El manejo estricto de excepciones y la validación matemática de cadenas de texto son fundamentales para proteger a los sistemas de información corrupta o mal formateada. La arquitectura implementada en este proyecto demuestra que anticiparse a los casos excepcionales (edge cases) y auditar críticamente cualquier código generado por herramientas de asistencia son prácticas indispensables para desplegar un software robusto, seguro y confiable.
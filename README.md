# IA como Herramienta no como Autor: Desarrollo Guiado y Validado de un Script en Python

## Analizador de Logs Basado en Criterio Técnico y Colaboración con IA

Este proyecto consiste en un script automatizado en Python diseñado para procesar, validar y diagnosticar de forma rigurosa archivos de registro (logs) de aplicaciones. El desarrollo prioriza el control de flujo seguro, el manejo de excepciones y la delimitación estratégica entre las capacidades de la Inteligencia Artificial y el criterio técnico del desarrollador humano.

---

## Estructura del Proyecto

Todos los archivos se encuentran ubicados en la raíz del directorio principal para garantizar la portabilidad y el uso directo de rutas relativas durante la ejecución:

*   `log_analyzer.py` - Script ejecutable principal que contiene la lógica de análisis y reporte.
*   `logs_buenos.txt` - Set de datos de prueba con formatos ideales y limpios.
*   `logs_con_errores.txt` - Set de datos de prueba con fallas estructurales, fechas lógicas imposibles y campos faltantes.
*   `README.md` - Documento de reflexión técnica y documentación de evidencias.

---

## Instrucciones de Ejecución

1. Abra una terminal en la ruta raíz del proyecto
2. Asegurate de tener instalado Python 3.
3. Ejecuta el comando:
   ```bash
   python3 log_analyzer.py

### ¿Qué partes del código fueron sugeridas o apoyadas por IA?

La generación de la estructura repetitiva de condicionales para contar severidades y el cascarón de formato estético de impresión en consola `(print("="*45))`

### ¿Qué partes fueron mi decisión?

El diseño del control de flujo defensivo, el análisis secuencial token por token se decidió en lugar de una expresión regular (Regex) genérica provista por la IA, permitiendo identificar la razón exacta por la cual falló la línea (si falló por la severidad, por falta de texto, o por una fecha inexistente en el calendario).

## La IA sugirió algo incorrecto, incompleto o mejorable.

Durante la fase de diseño de la validación de fechas, la IA sugirió inicialmente utilizar una expresión regular genérica para comprobar la estructura del campo temporal:

Sugerencia de la IA: `r'^\d{4}-\d{2}-\d{2}$'`

Problema: Al procesar el archivo logs_con_errores.txt, se identificó que la línea con la fecha `2025-02-31` (31 de febrero) era marcada como válida por el script. El Regex plano solo valida que existan 4 dígitos, un guion, 2 dígitos, un guion y otros 2 dígitos; es completamente incapaz de comprender que el mes de febrero no tiene 31 días.

Resolución: Se rechazó la implementación del Regex propuesto por la IA. En su lugar, se desarrolló la función `validar_fecha()` utilizando el módulo nativo datetime con el método `datetime.strptime()` dentro de un bloque estructurado `try-except`. Esto forzó al script a evaluar la validez real del calendario gregoriano, garantizando una validación rigurosa.

## Qué aprendi sobre el uso de IA como herramienta y no como reemplazo.

Soy fiel creyente que la Inteligencia Artificial es una herramienta de soporte excepcional para acelerar la escritura de código utilitario y plantillas visuales de la interfaz de consola. Sin embargo, carece por completo de la intuición para prever inconsistencias lógicas de negocio o datos corruptos del mundo real.

El criterio del programador sigue siendo indispensable para definir los límites de tolerancia a fallos del software, implementar arquitecturas defensivas y auditar cada salida automatizada, pero de igual forma, la Inteligencia Artificial me ayudo a acelerar el proceso, sólo hay que estar pendiente de su criterio, no dejarse llevar sólo por lo que dice la IA.

## Descripción de al menos dos archivos de prueba:

### Procesamiento de `logs_buenos.txt`
*   **Comportamiento:** El script lee de manera fluida todas las líneas del archivo ideal, clasificando perfectamente cada nivel de severidad.
*   **Resultado Exitoso en Consola:**

```text
=============================================
        RESUMEN DEL ANÁLISIS DE LOGS        
=============================================
Total de eventos significativos analizados: 4
Líneas mal formateadas o incompletas:      0
---------------------------------------------
Cantidad de eventos válidos por tipo:
  - INFO:    2
  - WARNING: 1
  - ERROR:   1
=============================================
```

### Procesamiento de `logs_con_errores.txt`
*   **Comportamiento:** El programa detecta de forma activa cada una de las anomalías introducidas a propósito en el archivo de prueba, desglosando la línea exacta y la razón específica de la falla sin interrumpir la ejecución del script.
*   **Resultado Exitoso en Consola:**

```text
=============================================
        RESUMEN DEL ANÁLISIS DE LOGS        
=============================================
Total de eventos significativos analizados: 5
Líneas mal formateadas o incompletas:      4
---------------------------------------------
Cantidad de eventos válidos por tipo:
  - INFO:    1
  - WARNING: 0
  - ERROR:   0
=============================================

[Detalle de Advertencias / Líneas con error]:
  * Línea 2: Fecha inválida o mal formateada: '2025-02-31' -> '[ERROR] 2025-02-31 Failed to connect to database'
  * Línea 3: Fecha inválida o mal formateada: 'Invalid' -> '[WARNING] Invalid password attempt'
  * Línea 4: Nivel de severidad inválido o ausente -> '[INVALID_KEYWORD] 2025-01-11 Unexpected tag format'
  * Línea 5: Información incompleta (falta fecha o mensaje) -> '[INFO] 2025-01-12'
=============================================
```

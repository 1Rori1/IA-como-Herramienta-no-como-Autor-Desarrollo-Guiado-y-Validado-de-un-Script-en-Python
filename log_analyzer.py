import os
from datetime import datetime

def validar_fecha(fecha_str):
    """
    Valida si una cadena de texto tiene el formato de fecha correcto YYYY-MM-DD
    y si corresponde a una fecha real del calendario (ej. evita 2025-02-31).
    """
    try:
        datetime.strptime(fecha_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def analizar_linea(linea):
    """
    Analiza una línea individual del archivo de log de forma secuencial y segura.
    Decisión de diseño: Se evita regex complejo para facilitar la legibilidad
    y el control de errores específicos en campos faltantes.
    """
    linea = linea.strip()
    if not linea:
        return None  # Línea vacía, se puede ignorar silenciosamente
    
    # 1. Detectar y validar el nivel de severidad
    severidades_validas = ["[INFO]", "[WARNING]", "[ERROR]"]
    token_severidad = None
    
    for sev in severidades_validas:
        if linea.startswith(sev):
            token_severidad = sev
            break
            
    if not token_severidad:
        # Caso borde: No inicia con un tag de severidad válido
        return {"valido": False, "razon": "Nivel de severidad inválido o ausente"}
    
    # Remover el tag para seguir analizando el resto de la línea
    resto = linea[len(token_severidad):].strip()
    
    # 2. Extraer y validar la fecha
    partes = resto.split(" ", 1)
    if len(partes) < 2:
        # Caso borde: Falta la fecha o falta el mensaje completamente
        return {"valido": False, "razon": "Información incompleta (falta fecha o mensaje)"}
        
    fecha_candidata = partes[0]
    mensaje = partes[1].strip()
    
    if not validar_fecha(fecha_candidata):
        # Caso borde: La estructura existe pero el formato de fecha o el día no es real
        return {"valido": False, "razon": f"Fecha inválida o mal formateada: '{fecha_candidata}'"}
        
    return {
        "valido": True,
        "severidad": token_severidad.replace("[", "").replace("]", ""),
        "fecha": fecha_candidata,
        "mensaje": mensaje
    }

def procesar_archivo_logs():
    """
    Control de flujo principal para la lectura del archivo y renderizado en consola.
    """
    ruta_archivo = input("Por favor, ingresa el nombre o ruta del archivo de logs (ej. logs_con_errores.txt): ").strip()
    
    if not os.path.exists(ruta_archivo):
        print(f"\n[Error Crítico] El archivo '{ruta_archivo}' no existe en el directorio actual.")
        return

    # Contadores para el resumen estadístico
    total_lineas_procesadas = 0
    conteo_severidad = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    lineas_mal_formateadas = 0
    detalles_errores = []

    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            for num_linea, linea in enumerate(archivo, 1):
                # Omitir líneas completamente vacías sin sumarlas a estadísticas
                if not linea.strip():
                    continue
                    
                total_lineas_procesadas += 1
                resultado = analizar_linea(linea)
                
                if resultado is None:
                    continue
                elif resultado["valido"]:
                    sev = resultado["severidad"]
                    conteo_severidad[sev] += 1
                else:
                    lineas_mal_formateadas += 1
                    detalles_errores.append(f"Línea {num_linea}: {resultado['razon']} -> '{linea.strip()}'")
                    
    except Exception as e:
        print(f"\n[Error Crítico] Ocurrió un error inesperado al leer el archivo: {e}")
        return

    # --- Presentación de resultados claros en Consola ---
    print("\n" + "="*45)
    print("        RESUMEN DEL ANÁLISIS DE LOGS        ")
    print("="*45)
    print(f"Total de eventos significativos analizados: {total_lineas_procesadas}")
    print(f"Líneas mal formateadas o incompletas:      {lineas_mal_formateadas}")
    print("-"*45)
    print("Cantidad de eventos válidos por tipo:")
    print(f"  - INFO:    {conteo_severidad['INFO']}")
    print(f"  - WARNING: {conteo_severidad['WARNING']}")
    print(f"  - ERROR:   {conteo_severidad['ERROR']}")
    print("="*45)

    if detalles_errores:
        print("\n[Detalle de Advertencias / Líneas con error]:")
        for err in detalles_errores:
            print(f"  * {err}")
        print("="*45)

if __name__ == "__main__":
    procesar_archivo_logs()
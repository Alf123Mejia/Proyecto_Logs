import re

def analizar_logs(ruta_archivo):
    # Tu decisión de arquitectura: Un diccionario para escalar mejor
    resumen = {'INFO': 0, 'WARNING': 0, 'ERROR': 0, 'INVALIDAS': 0}
    
    # La regla estricta que definimos para los logs válidos
    patron = r"^\[(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\] (INFO|WARNING|ERROR) - (.*)$"
    
    try:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            lineas = archivo.readlines()
            
            for linea in lineas:
                linea_limpia = linea.strip()
                
                # Si la línea está completamente vacía, la saltamos
                if not linea_limpia:
                    continue
                    
                # Aplicamos la regex para ver si cumple tu estándar
                coincidencia = re.match(patron, linea_limpia)
                
                if coincidencia:
                    # Si coincide, extraemos la severidad (es el grupo 2 en la regex)
                    severidad = coincidencia.group(2)
                    resumen[severidad] += 1
                else:
                    # Si falla por cualquier mínima regla, a inválidas
                    resumen['INVALIDAS'] += 1
                    
        # Imprimimos el resultado de tu análisis
        print("=== REPORTE DE ANÁLISIS DE LOGS ===")
        print(f"Total INFO:      {resumen['INFO']}")
        print(f"Total WARNING:   {resumen['WARNING']}")
        print(f"Total ERROR:     {resumen['ERROR']}")
        print(f"Líneas Inválidas: {resumen['INVALIDAS']}")
        print("===================================")
            
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{ruta_archivo}'.")

if __name__ == '__main__':
    archivo_prueba = 'logs_prueba.txt'
    analizar_logs(archivo_prueba)
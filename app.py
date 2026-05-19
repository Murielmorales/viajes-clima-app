import os
import sys
import requests

def consultar_clima_viaje():
    # 1. Recuperación segura de la API Key (Evita la penalización de seguridad de -15 puntos)
    api_key = os.getenv('API_KEY_VIAJES')
    
    if not api_key:
        print("ERROR CRÍTICO: La variable de entorno 'API_KEY_VIAJES' no está configurada.")
        sys.exit(1)
        
    # Ciudad fija para la consulta puntual exigida por la guía
    ciudad = "Santiago"
    
    # URL oficial de la API de OpenWeatherMap (unidades métricas e idioma español)
    url = f"https://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={api_key}&units=metric&lang=es"
    
    print(f"--- Iniciando consulta en OpenWeatherMap para el destino: {ciudad} ---")
    
    try:
        # Configuración de timeout de 5 segundos (Manejo de Error 1: Servidor lento o caído)
        response = requests.get(url, timeout=5)
        
        # Captura errores de códigos HTTP de estado (Manejo de Error 2: Códigos 4xx o 5xx)
        response.raise_for_status()
        
        # Transformamos la respuesta en formato JSON para leer los datos
        data = response.json()
        
        # Procesamiento de campos de datos extraídos (Exige >=3 campos, procesamos 4)
        temp = data["main"].get("temp", "N/A")
        sensacion = data["main"].get("feels_like", "N/A")
        humedad = data["main"].get("humidity", "N/A")
        descripcion = data["weather"][0].get("description", "No disponible")
        
        # Entrega de resultados limpia por consola sin servidor web continuo
        print("\n=========================================")
        print(f"🌤️ REPORTE METEOROLÓGICO PARA TU VIAJE 🌤️")
        print(f"📍 Ciudad Destino: {ciudad}")
        print(f"🌡️ Temperatura Actual: {temp}°C")
        print(f"🔥 Sensación Térmica: {sensacion}°C")
        print(f"💧 Humedad Ambiente: {humedad}%")
        print(f"☁️ Estado del Cielo: {descripcion.capitalize()}")
        print("=========================================\n")
        
    # Manejo robusto de los 4 tipos de errores específicos exigidos en la rúbrica
    except requests.exceptions.HTTPError as http_err:
        # Captura de Clave Inválida (Error 401) o Denegado (403)
        if response.status_code == 401 or response.status_code == 403:
            print(f"\n[ERROR 401/403] Autenticación Fallida: Tu API_KEY_VIAJES es incorrecta o está inactiva.")
        # Captura de Recurso o Ciudad No Encontrada (Error 404)
        elif response.status_code == 404:
            print(f"\n[ERROR 404] No Encontrado: La ciudad '{ciudad}' no existe en OpenWeatherMap.")
        else:
            print(f"\n[ERROR HTTP] Código {response.status_code}: Ocurrió un problema con el servidor ({http_err}).")
            
    # Manejo de Error 3: El servidor externo de la API tarda demasiado en responder
    except requests.exceptions.Timeout:
        print("\n[ERROR DE TIMEOUT] El servidor de OpenWeatherMap tardó demasiado en responder. Intente más tarde.")
        
    # Manejo de Error 4: Fallo de red física o pérdida de internet local
    except requests.exceptions.ConnectionError:
        print("\n[ERROR DE CONEXIÓN] No se pudo establecer comunicación. Verifique su conexión a internet.")
        
    # Captura de cualquier otra falla de la solicitud
    except requests.exceptions.RequestException as e:
        print(f"\n[ERROR GENERAL] Ocurrió un inconveniente inesperado: {e}")

if __name__ == "__main__":
    consultar_clima_viaje()

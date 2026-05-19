# Solución de Software Profesional: Guía del Clima para Viajes

## Contexto y Narrativa del Proyecto
* **Stakeholder:** Un **Asesor de Viajes Corporativo (Concierge de Hotel)** que debe gestionar itinerarios y recomendar actividades al aire libre para pasajeros exigentes en tiempo real.
* **Propuesta de Valor:** Esta herramienta elimina la dificultad de buscar manualmente reportes meteorológicos en portales web públicos. Al automatizar la consulta directa a la API de OpenWeatherMap, el asesor obtiene datos precisos (Temperatura, Humedad, Sensación térmica y Estado del cielo) en un solo segundo a través de la consola, optimizando los tiempos de atención al cliente y garantizando decisiones de viaje seguras.

## Guía de Configuración de Variables de Entorno
Para resguardar la seguridad y evitar la exposición de credenciales, el sistema requiere la configuración de la siguiente variable en el sistema host:
* `API_KEY_VIAJES`: Clave alfanumérica provista por OpenWeatherMap.

### Comandos de configuración local:
* **En Linux / macOS / Git Bash:** `export API_KEY_VIAJES="af44971a36c54b0aeeeaf7e8dc524261"`
* **En Windows PowerShell:** `$env:API_KEY_VIAJES="af44971a36c54b0aeeeaf7e8dc524261"`

## Instrucciones para la Ejecución del Contenedor
El despliegue está completamente automatizado. Para construir la imagen e iniciar la consulta puntual dentro del contenedor, ejecute en la raíz del proyecto:

```bash
bash build.sh


\# 👽 OpenCode \& OpenChamber AutoConfig 👽

\### \*Mainframe Interface v6.4 - Official Control Panel\*



!\[Version](https://img.shields.io/badge/Version-6.4-00FF00?style=for-the-badge\&labelColor=black)

!\[License](https://img.shields.io/badge/License-MIT-00BCFF?style=for-the-badge\&labelColor=black)

!\[Python](https://img.shields.io/badge/Python-3.x-FFFF00?style=for-the-badge\&labelColor=black)



\*\*OpenCode \& OpenChamber AutoConfig\*\* es una solución integral para la orquestación y despliegue del ecosistema de inteligencia artificial \*\*OpenCode\*\*. Mediante una interfaz retro-futurista inspirada en las terminales clásicas de los 80, este panel automatiza la configuración de entornos de IA locales, eliminando la necesidad de comandos manuales complejos.



\---



\## 📸 Vista Previa del Sistema



> Interfaz de control con estética "Marte" para la gestión de servidores y procesos.



| PANTALLA DE INICIO | CONFIGURACIÓN |

| :---: | :---: |

| !\[Main Interface](./img/Screenshot\_1.png) | !\[Config Panel](./img/Screenshot\_2.png) |



| SELECCIÓN DE PROVEEDOR | MONITOR DE SISTEMA | ESTADO ONLINE |

| :---: | :---: | :---: |

| !\[Provider](./img/Screenshot\_3.png) | !\[Log Monitor](./img/Screenshot\_4.png) | !\[Status](./img/Screenshot\_5.png) |



\---



\## 📂 Estructura del Proyecto



El repositorio mantiene una organización modular para facilitar su mantenimiento:



\*   \*\*`Source/`\*\*: Núcleo del software (`auto-configurador.py`).

\*   \*\*`img/`\*\*: Recursos visuales y capturas de pantalla de la interfaz.

\*   \*\*`README.md`\*\*: Documentación técnica y guía de usuario.



\---



\## 🚀 ¿Qué soluciona este proyecto?



Configurar un entorno de IA local suele ser un proceso propenso a errores. Este mainframe automatiza los siguientes hitos técnicos:



1\.  \*\*Validación de Entorno:\*\* Verifica la instalación de Node.js en el sistema operativo.

2\.  \*\*Despliegue de CLI:\*\* Instala automáticamente la herramienta de línea de comandos `opencode-ai` vía NPM.

3\.  \*\*Inyección en Editores (VS Code):\*\* Localiza el archivo `settings.json` del usuario y vincula automáticamente la URL de la API de OpenChamber (`http://127.0.0.1:54009`).

4\.  \*\*Gestor de Dependencias:\*\* Crea el entorno de configuración e instala plugins para `OpenAI`, `Ollama` y `LM Studio`.

5\.  \*\*Gestión de Red:\*\* Detecta y finaliza procesos que bloqueen el puerto 54009 para asegurar un despliegue sin conflictos.



\---



\## 🛠️ Instalación y Uso



\### Requisitos Mínimos

\*   \*\*Python 3.10+\*\* (con librerías `tkinter` activas).

\*   \*\*Node.js \& NPM\*\* instalados globalmente.

\*   \*\*Windows OS\*\* (Optimizado para la gestión de rutas `%APPDATA%`).



\### Ejecución Directa

Clona el repositorio y lanza el mainframe desde la terminal:



```powershell

\# 1. Clonar el repositorio

git clone https://github.com/TobaTobinTobinsky/OpenCodeOpenChamberAutoConfig.git



\# 2. Acceder al directorio

cd OpenCodeOpenChamberAutoConfig



\# 3. Iniciar el configurador

python Source/auto-configurador.py

```



\---



\## 🕹️ Guía de Operación



```text

1\. \[ 1. INSTALAR/REPARAR ]: El sistema verifica dependencias, instala los plugins de 

&#x20;  Node.js y configura los editores de código automáticamente.



2\. \[ 2. INICIAR SERVIDOR ]: 

&#x20;  - Se despliega el panel de Configuración de Protocolo.

&#x20;  - Seleccione su proveedor de IA (ej. opencode-zen o ollama).

&#x20;  - Ingrese el token de autenticación si es requerido.

&#x20;  - Presione \[ ACTIVAR SERVICIO ].



3\. System Monitor: Observe la consola lateral. Cuando el estado cambie a ONLINE 

&#x20;  en color verde, su servidor estará listo para procesar peticiones.

```



\---



\## 🛠️ Tecnologías Core



```text

\- Frontend: Interfaz construida en Tkinter con renderizado de bordes 3D y paleta monocromática.

\- Backend: Gestión de subprocesos mediante subprocess y ejecución asíncrona con threading.

\- Automatización: Manipulación de archivos JSON y limpieza de puertos mediante comandos de sistema.

```



\---



\## 🛸 Autor

\*\*Desarrollado por:\*\* TobaTobinTobinsky  

\*"Llevando la programación a la frontera marciana."\*



\---



\## 📄 Licencia

Este proyecto se distribuye bajo la licencia \*\*MIT\*\*. Se permite el uso, modificación y distribución gratuita.


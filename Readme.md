👽 OpenCode \& OpenChamber AutoConfig 👽

Mainframe Interface v6.4 - Official Control Panel

!\[alt text](https://img.shields.io/badge/Version-6.4-00FF00?style=for-the-badge\&labelColor=black)



!\[alt text](https://img.shields.io/badge/License-MIT-00BCFF?style=for-the-badge\&labelColor=black)



!\[alt text](https://img.shields.io/badge/Python-3.x-FFFF00?style=for-the-badge\&labelColor=black)

OpenCode \& OpenChamber AutoConfig es una solución para la orquestación y despliegue del ecosistema de inteligencia artificial OpenCode. Con una interfaz retro-futurista inspirada en las terminales clásicas, este panel elimina la complejidad de configurar entornos de IA locales.

📸 Vista Previa del Sistema

!\[alt text](./img/Screenshot\_1.png)

!\[alt text](./img/Screenshot\_2.png)

!\[alt text](./img/Screenshot\_3.png)

!\[alt text](./img/Screenshot\_4.png)

!\[alt text](./img/Screenshot\_5.png)



Interfaz de control con estética "Marte" para la gestión de servidores.

📂 Estructura del Proyecto

El repositorio está organizado de la siguiente manera para mantener la modularidad:

Source/: Contiene el código fuente principal (auto-configurador.py).

img/: Recursos visuales y capturas de pantalla de la interfaz.

README.md: Documentación técnica y guía de usuario (este archivo).

🚀 ¿Qué soluciona este proyecto?

Configurar un entorno de desarrollo para IA local suele ser tedioso. Este script automatiza los siguientes hitos:

Validación de Entorno: Comprueba la presencia de Node.js en el sistema.

Despliegue de CLI: Instala automáticamente opencode-ai vía NPM si no se detecta.

Inyección en Editores (VS Code): Localiza el archivo settings.json de Visual Studio Code y añade automáticamente la URL de la API de OpenChamber (http://127.0.0.1:54009).

Gestor de Dependencias Local: Crea un directorio de configuración en el perfil del usuario e instala los SDKs necesarios (openai-compatible, ollama, lmstudio).

Control de Puertos: Detecta y finaliza procesos que estén bloqueando el puerto 54009 para asegurar un inicio limpio del servidor.

🛠️ Instalación y Uso

Requisitos Mínimos

Python 3.10+ (con soporte para Tkinter).

Node.js instalado en el sistema.

Windows OS (Optimizado para la gestión de rutas %APPDATA% y %USERPROFILE%).

Ejecución

Clona el repositorio y lanza el panel de control:

code

Bash

\# Clonar el repositorio

git clone https://github.com/TobaTobinTobinsky/OpenCodeOpenChamberAutoConfig.git



\# Entrar al directorio

cd OpenCodeOpenChamberAutoConfig



\# Ejecutar desde la carpeta Source

python Source/auto-configurador.py

🕹️ Guía de Operación

\[ 1. INSTALAR/REPARAR ]: Ejecuta este paso primero. El sistema preparará las carpetas, instalará los plugins de Node.js y configurará tus editores de código automáticamente.

\[ 2. INICIAR SERVIDOR ]: Se abrirá un panel de "Configuración de Protocolo".

Selecciona tu proveedor (ej. opencode-zen o ollama).

Introduce tu clave o token si es necesario.

Presiona \[ ACTIVAR SERVICIO ].

System Monitor: El panel derecho mostrará en tiempo real los logs del servidor. Si el estado cambia a ONLINE en verde, tu sistema está listo para recibir peticiones de IA.

🛠️ Tecnologías Core

Frontend: Tkinter con estilos personalizados (Bordes 3D, paleta monocromática).

Backend: Subprocess \& Multithreading (para evitar bloqueos de la GUI).

Automatización: Regex y JSON parsing para la edición de configuraciones de terceros.

🛸 Autor

Desarrollado con pasión por TobaTobinTobinsky.

"Llevando la programación a la frontera marciana."

📄 Licencia

Este proyecto se distribuye bajo la licencia MIT. Siéntete libre de usarlo, modificarlo y mejorarlo.


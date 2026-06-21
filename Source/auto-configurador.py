# -*- coding: utf-8 -*-
"""
File Name: auto-configurador.py
Descripción: Interfaz gráfica de usuario (GUI) de estilo retro para la instalación,
             configuración y gestión del servidor OpenCode y OpenChamber.
Author: TobaTobinTobinsky
Date: 21/06/2026
Version: N/A
License: MIT License
"""

import os
import sys
import json
import subprocess
import threading
import tkinter as tk
from tkinter import scrolledtext, ttk
import urllib.request
import re

class PanelControlMarciano:
    """
    Clase principal que representa el panel de control de OpenCode.
    Gestiona la interfaz gráfica, la instalación de dependencias y la ejecución
    del servidor de inteligencia artificial.
    """
    def __init__(self):
        """
        Inicializa la ventana principal, define la paleta de colores,
        configura las rutas de entorno y arranca la interfaz gráfica.
        """
        self.root = tk.Tk()
        self.root.title("👽 OpenCode OpenChamber Auto-Config - CONTROL PANEL v6.4 👽")
        self.root.geometry("1000x700")
        self.root.configure(bg="black")

        # Paleta de Colores Arcaica Original
        self.verde_marte = "#00FF00"
        self.azul_marte = "#00BCFF"
        self.amarillo_marte = "#FFFF00"
        self.gris_oscuro = "#151515"
        self.fuente_retro = ("Courier New", 10, "bold")
        self.fuente_titulo = ("Courier New", 12, "bold")

        # Configuración de rutas de directorios del sistema
        self.config_dir = os.path.join(os.environ.get("USERPROFILE", ""), ".config", "opencode")
        self.app_data = os.environ.get("APPDATA", "")
        self.servidor_proceso = None

        self.crear_interfaz()
        self.mensaje_bienvenida()

        # Protocolo para asegurar el cierre limpio de subprocesos al salir
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar_todo)

    def log(self, texto):
        """
        Escribe un mensaje en la consola de registro (log) de la interfaz gráfica.

        Args:
            texto (str): El mensaje de texto que se desea mostrar en el log.
        """
        self.txt_log.configure(state='normal')
        self.txt_log.insert(tk.END, texto + "\n")
        self.txt_log.see(tk.END)
        self.txt_log.configure(state='disabled')
        self.root.update()

    def crear_boton_arcaico(self, parent, text, color, command):
        """
        Crea un botón con un diseño retro de bordes 3D exagerados y efectos visuales al pasar el cursor.

        Args:
            parent (tk.Widget): El contenedor padre donde se ubicará el botón.
            text (str): El texto que mostrará el botón.
            color (str): El color hexadecimal para el texto y los bordes.
            command (callable): La función que se ejecutará al hacer clic en el botón.

        Returns:
            tk.Button: El botón configurado con el estilo retro.
        """
        btn = tk.Button(
            parent, text=text, font=self.fuente_retro,
            bg="black", fg=color,
            activebackground=color, activeforeground="black",
            relief="raised", bd=6, # Bordes exagerados 3D
            highlightthickness=2, highlightbackground=color,
            command=command, padx=10, pady=5
        )

        # Efectos Visuales (Hover y Focus)
        btn.bind("<Enter>", lambda e: btn.config(bg=self.gris_oscuro, fg=self.amarillo_marte))
        btn.bind("<Leave>", lambda e: btn.config(bg="black", fg=color))
        btn.bind("<FocusIn>", lambda e: btn.config(highlightbackground=self.amarillo_marte))
        btn.bind("<FocusOut>", lambda e: btn.config(highlightbackground=color))

        return btn

    def crear_interfaz(self):
        """
        Construye la estructura visual de la aplicación, incluyendo el banner superior,
        la barra lateral de acciones y el panel de monitoreo del sistema.
        """
        # Banner Superior
        header = tk.Frame(self.root, bg="black")
        header.pack(fill="x", pady=5)
        tk.Label(header, text="="*80, bg="black", fg=self.azul_marte).pack()
        tk.Label(header, text=" OPENCODE + OPENCHAMBER :: MAINFRAME INTERFACE ",
                 font=self.fuente_titulo, bg="black", fg=self.azul_marte).pack()
        tk.Label(header, text="="*80, bg="black", fg=self.azul_marte).pack()

        # CONTENEDOR PRINCIPAL (SIDEBAR + CONSOLA)
        container = tk.Frame(self.root, bg="black")
        container.pack(fill="both", expand=True, padx=10, pady=5)

        # SIDEBAR IZQUIERDA (BOTONES)
        self.sidebar = tk.LabelFrame(container, text="[ ACCIONES ]", font=self.fuente_retro,
                                     bg="black", fg=self.verde_marte, bd=2, relief="groove")
        self.sidebar.pack(side="left", fill="y", padx=5, pady=5)

        # Botones en la Sidebar
        self.btn_setup = self.crear_boton_arcaico(
            self.sidebar, "[ 1. INSTALAR/REPARAR ]", self.verde_marte, self.ejecutar_setup_hilo
        )
        self.btn_setup.pack(fill="x", padx=10, pady=15)

        self.btn_serve = self.crear_boton_arcaico(
            self.sidebar, "[ 2. INICIAR SERVIDOR ]", self.azul_marte, self.popup_config_servidor
        )
        self.btn_serve.pack(fill="x", padx=10, pady=15)

        tk.Label(self.sidebar, text="\n[ ESTADO ]", font=self.fuente_retro, bg="black", fg=self.amarillo_marte).pack()
        self.lbl_status = tk.Label(self.sidebar, text="OFFLINE", font=self.fuente_retro, bg="black", fg="red")
        self.lbl_status.pack()

        # CONSOLA DERECHA (LOG)
        self.panel_log = tk.LabelFrame(container, text="[ SYSTEM MONITOR ]", font=self.fuente_retro,
                                       bg="black", fg=self.azul_marte, bd=2, relief="groove")
        self.panel_log.pack(side="right", fill="both", expand=True, padx=5, pady=5)

        self.txt_log = scrolledtext.ScrolledText(self.panel_log, font=self.fuente_retro, bg="black",
                                                 fg=self.verde_marte, state='disabled', borderwidth=0,
                                                 insertbackground=self.verde_marte)
        self.txt_log.pack(fill="both", expand=True, padx=5, pady=5)

    def mensaje_bienvenida(self):
        """
        Muestra los mensajes iniciales de bienvenida y recomendaciones en la consola de log.
        """
        self.log(">>> SISTEMA CARGADO.")
        self.log(">>> [!] RECOMENDACIÓN:")
        self.log(">>> Ejecute el botón [INSTALAR/REPARAR] antes de iniciar")
        self.log(">>> por motivos de seguridad y estabilidad del entorno.")
        self.log("-" * 60)

    def popup_config_servidor(self):
        """
        Muestra una ventana emergente (modal) para configurar el proveedor de IA
        y el token de autenticación antes de iniciar el servidor.
        """
        popup = tk.Toplevel(self.root)
        popup.title("CONFIGURACIÓN DE PROTOCOLO")
        popup.geometry("450x350")
        popup.configure(bg="#050505")
        popup.resizable(False, False)
        popup.transient(self.root)
        popup.grab_set()

        tk.Label(popup, text="[ SELECCIONE SERVICIO ]", font=self.fuente_retro,
                 bg="#050505", fg=self.amarillo_marte).pack(pady=15)

        # Desplegable - Por defecto OpenCode Zen
        tk.Label(popup, text="IA Provider:", font=self.fuente_retro, bg="#050505", fg=self.verde_marte).pack()
        prov_var = tk.StringVar(value="opencode-zen") # <--- ZEN POR DEFECTO
        combo = ttk.Combobox(popup, textvariable=prov_var, font=self.fuente_retro, state="readonly")
        combo['values'] = ("opencode-zen", "lmstudio", "ollama", "openai", "anthropic")
        combo.pack(pady=5)

        # Password / Token
        tk.Label(popup, text="Password / Token:", font=self.fuente_retro, bg="#050505", fg=self.verde_marte).pack(pady=(10,0))
        ent_token = tk.Entry(popup, font=self.fuente_retro, bg="black", fg=self.verde_marte, show="*", bd=3)
        ent_token.pack(pady=5, padx=30, fill="x")
        ent_token.focus_set()

        def ok():
            """Procesa la selección del usuario y cierra el popup para iniciar el servidor."""
            p, t = prov_var.get(), ent_token.get().strip()
            popup.destroy()
            self.iniciar_servidor_final(p, t)

        btn_go = self.crear_boton_arcaico(popup, "[ ACTIVAR SERVICIO ]", self.azul_marte, ok)
        btn_go.pack(pady=30)

    def liberar_puerto(self, puerto):
        """
        Busca y finaliza de forma forzada cualquier proceso que esté utilizando el puerto especificado.

        Args:
            puerto (int o str): El número de puerto que se desea liberar.
        """
        try:
            # Busca el PID del proceso que escucha en el puerto indicado (específico de Windows)
            comando = f'netstat -ano | findstr :{puerto}'
            resultado = subprocess.check_output(comando, shell=True).decode()
            pids = set(re.findall(r'\s+(\d+)\s*$', resultado, re.MULTILINE))
            for pid in pids:
                self.log(f"[*] Puerto {puerto} en uso. Taskkill PID: {pid}")
                subprocess.run(f"taskkill /F /PID {pid}", shell=True, capture_output=True)
        except: pass

    def ejecutar_setup_hilo(self):
        """
        Inicia el proceso de instalación y reparación en un hilo secundario
        para evitar que la interfaz gráfica se congele.
        """
        threading.Thread(target=self.core_setup_logic, daemon=True).start()

    def core_setup_logic(self):
        """
        Ejecuta la lógica central de instalación: verifica Node.js, instala la CLI de opencode,
        descarga dependencias, genera el archivo de configuración y actualiza los editores de código.
        """
        self.log("[1/6] Verificando Node.js...")
        if subprocess.run("where node", shell=True, capture_output=True).returncode != 0:
            self.log("[!] ERROR: Node.js no detectado."); return

        self.log("[2/6] Verificando CLI...")
        if subprocess.run("where opencode", shell=True, capture_output=True).returncode != 0:
            self.log("      Instalando opencode-ai...")
            subprocess.run("npm install -g opencode-ai@latest", shell=True)

        self.log("[3/6] Instalando dependencias en config...")
        if not os.path.exists(self.config_dir): os.makedirs(self.config_dir)
        subprocess.run("npm init -y", shell=True, cwd=self.config_dir, capture_output=True)
        subprocess.run("npm install opencode-lmstudio@latest opencode-ollama@latest @ai-sdk/openai-compatible@latest",
                       shell=True, cwd=self.config_dir)

        self.log("[4/6] Generando opencode.json...")
        config = {
            "$schema": "https://opencode.ai/config.json",
            "plugin": ["opencode-lmstudio@latest", "opencode-ollama@latest"],
            "provider": {
                "lmstudio": {
                    "npm": "@ai-sdk/openai-compatible", "name": "LM Studio",
                    "options": {"baseURL": "http://127.0.0.1:1234/v1", "apiKey": "lmstudio"}
                }
            }
        }
        with open(os.path.join(self.config_dir, "opencode.json"), "w") as f:
            json.dump(config, f, indent=2)

        self.log("[5/6] Inyectando en editores...")
        api_url = "http://127.0.0.1:54009"
        if os.path.exists(self.app_data):
            # Busca carpetas de editores (como VS Code) para inyectar la URL de la API
            for folder in os.listdir(self.app_data):
                s_path = os.path.join(self.app_data, folder, "User", "settings.json")
                if os.path.exists(os.path.dirname(s_path)):
                    try:
                        data = {}
                        if os.path.exists(s_path):
                            with open(s_path, "r", encoding="utf-8", errors="ignore") as f:
                                # Limpieza de comas finales inválidas en JSON antes de parsear
                                raw = re.sub(r',(\s*[}\]])', r'\1', f.read())
                                data = json.loads(raw) if raw.strip() else {}
                        data["openchamber.apiUrl"] = api_url
                        with open(s_path, "w", encoding="utf-8") as f:
                            json.dump(data, f, indent=4)
                        self.log(f"      -> Configurado: {folder}")
                    except: pass

        self.log("[6/6] Setup terminado.")

    def iniciar_servidor_final(self, provider, token):
        """
        Detiene instancias previas, libera el puerto e inicia el servidor de opencode
        en un hilo secundario, gestionando la autenticación si es requerida.

        Args:
            provider (str): El proveedor de IA seleccionado (ej. 'opencode-zen', 'ollama').
            token (str): El token o contraseña de autenticación para el servicio.
        """
        # Limpieza previa de procesos existentes
        if self.servidor_proceso:
            subprocess.run(f"taskkill /F /T /PID {self.servidor_proceso.pid}", shell=True, capture_output=True)

        self.liberar_puerto(54009)

        def run():
            """Ejecuta el proceso del servidor y redirige su salida estándar al log."""
            if token:
                self.log(f"[*] Ejecutando login en {provider}...")
                cmd_login = f"opencode providers login --provider {provider}"
                # FIX: Quitamos capture_output=True que no existe en Popen
                p_login = subprocess.Popen(cmd_login, shell=True, stdin=subprocess.PIPE,
                                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
                p_login.communicate(input=token)

            self.log("[*] Iniciando servidor en puerto 54009...")
            env = os.environ.copy()
            env["OPENCODE_SERVER_PASSWORD"] = token if token else "marte123"

            self.servidor_proceso = subprocess.Popen(
                "opencode serve --port 54009",
                shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, env=env
            )

            self.lbl_status.config(text="ONLINE", fg=self.verde_marte)

            # Lee y muestra la salida del servidor en tiempo real
            for line in iter(self.servidor_proceso.stdout.readline, ""):
                self.log(f" [SRV] {line.strip()}")

            self.lbl_status.config(text="OFFLINE", fg="red")

        threading.Thread(target=run, daemon=True).start()

    def cerrar_todo(self):
        """
        Detiene de forma segura el proceso del servidor activo y cierra la aplicación por completo.
        """
        if self.servidor_proceso:
            subprocess.run(f"taskkill /F /T /PID {self.servidor_proceso.pid}", shell=True, capture_output=True)
        self.root.destroy()
        sys.exit(0)

if __name__ == "__main__":
    # Estilo oscuro para el Combobox (se requiere un root temporal para aplicar el estilo)
    style_root = tk.Tk()
    style_root.withdraw()
    st = ttk.Style()
    st.theme_use('clam')
    st.configure("TCombobox", fieldbackground="black", background="#151515", foreground="#00FF00")

    app = PanelControlMarciano()
    app.root.mainloop()
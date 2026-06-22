# -*- coding: utf-8 -*-
"""
File Name: auto-configurador.py
Descripción: Interfaz gráfica de usuario (GUI) de estilo retro para la instalación,
             configuración y gestión del servidor OpenCode y OpenChamber.
Author: TobaTobinTobinsky
Date: 21/06/2026
Version: 6.4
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
        self.root.title("👽 OpenCode - CONTROL PANEL v6.4 👽")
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
        """Escribe un mensaje en la consola de registro."""
        self.txt_log.configure(state='normal')
        self.txt_log.insert(tk.END, texto + "\n")
        self.txt_log.see(tk.END)
        self.txt_log.configure(state='disabled')
        self.root.update()

    def crear_boton_arcaico(self, parent, text, color, command):
        """Crea un botón con diseño retro."""
        btn = tk.Button(
            parent, text=text, font=self.fuente_retro,
            bg="black", fg=color,
            activebackground=color, activeforeground="black",
            relief="raised", bd=6,
            highlightthickness=2, highlightbackground=color,
            command=command, padx=10, pady=5
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=self.gris_oscuro, fg=self.amarillo_marte))
        btn.bind("<Leave>", lambda e: btn.config(bg="black", fg=color))
        return btn

    def crear_interfaz(self):
        """Construye la estructura visual de la aplicación."""
        header = tk.Frame(self.root, bg="black")
        header.pack(fill="x", pady=5)
        tk.Label(header, text="="*80, bg="black", fg=self.azul_marte).pack()
        tk.Label(header, text=" OPENCODE + OPENCHAMBER :: MAINFRAME INTERFACE ",
                 font=self.fuente_titulo, bg="black", fg=self.azul_marte).pack()
        tk.Label(header, text="="*80, bg="black", fg=self.azul_marte).pack()

        container = tk.Frame(self.root, bg="black")
        container.pack(fill="both", expand=True, padx=10, pady=5)

        # SIDEBAR
        self.sidebar = tk.LabelFrame(container, text="[ ACCIONES ]", font=self.fuente_retro,
                                     bg="black", fg=self.verde_marte, bd=2, relief="groove")
        self.sidebar.pack(side="left", fill="y", padx=5, pady=5)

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

        # CONSOLA
        self.panel_log = tk.LabelFrame(container, text="[ SYSTEM MONITOR ]", font=self.fuente_retro,
                                       bg="black", fg=self.azul_marte, bd=2, relief="groove")
        self.panel_log.pack(side="right", fill="both", expand=True, padx=5, pady=5)

        self.txt_log = scrolledtext.ScrolledText(self.panel_log, font=self.fuente_retro, bg="black",
                                                 fg=self.verde_marte, state='disabled', borderwidth=0,
                                                 insertbackground=self.verde_marte)
        self.txt_log.pack(fill="both", expand=True, padx=5, pady=5)

    def mensaje_bienvenida(self):
        self.log(">>> SISTEMA CARGADO.")
        self.log(">>> [!] RECOMENDACIÓN: Ejecute [INSTALAR/REPARAR] primero.")
        self.log("-" * 60)

    def popup_config_servidor(self):
        popup = tk.Toplevel(self.root)
        popup.title("CONFIGURACIÓN DE PROTOCOLO")
        popup.geometry("450x350")
        popup.configure(bg="#050505")
        popup.resizable(False, False)
        popup.transient(self.root)
        popup.grab_set()

        tk.Label(popup, text="[ SELECCIONE SERVICIO ]", font=self.fuente_retro, bg="#050505", fg=self.amarillo_marte).pack(pady=15)

        tk.Label(popup, text="IA Provider:", font=self.fuente_retro, bg="#050505", fg=self.verde_marte).pack()
        prov_var = tk.StringVar(value="opencode-zen")
        combo = ttk.Combobox(popup, textvariable=prov_var, font=self.fuente_retro, state="readonly")
        combo['values'] = ("opencode-zen", "lmstudio", "ollama", "openai", "anthropic")
        combo.pack(pady=5)

        tk.Label(popup, text="Password / Token:", font=self.fuente_retro, bg="#050505", fg=self.verde_marte).pack(pady=(10,0))
        ent_token = tk.Entry(popup, font=self.fuente_retro, bg="black", fg=self.verde_marte, show="*", bd=3)
        ent_token.pack(pady=5, padx=30, fill="x")

        def ok():
            p, t = prov_var.get(), ent_token.get().strip()
            popup.destroy()
            self.iniciar_servidor_final(p, t)

        btn_go = self.crear_boton_arcaico(popup, "[ ACTIVAR SERVICIO ]", self.azul_marte, ok)
        btn_go.pack(pady=30)

    def liberar_puerto(self, puerto):
        try:
            comando = f'netstat -ano | findstr :{puerto}'
            resultado = subprocess.check_output(comando, shell=True).decode()
            pids = set(re.findall(r'\s+(\d+)\s*$', resultado, re.MULTILINE))
            for pid in pids:
                self.log(f"[*] Puerto {puerto} en uso. Taskkill PID: {pid}")
                subprocess.run(f"taskkill /F /PID {pid}", shell=True, capture_output=True)
        except: pass

    def ejecutar_setup_hilo(self):
        threading.Thread(target=self.core_setup_logic, daemon=True).start()

    def core_setup_logic(self):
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
            for folder in os.listdir(self.app_data):
                s_path = os.path.join(self.app_data, folder, "User", "settings.json")
                if os.path.exists(os.path.dirname(s_path)):
                    try:
                        data = {}
                        if os.path.exists(s_path):
                            with open(s_path, "r", encoding="utf-8", errors="ignore") as f:
                                raw = re.sub(r',(\s*[}\]])', r'\1', f.read())
                                data = json.loads(raw) if raw.strip() else {}
                        data["openchamber.apiUrl"] = api_url
                        with open(s_path, "w", encoding="utf-8") as f:
                            json.dump(data, f, indent=4)
                        self.log(f"      -> Configurado: {folder}")
                    except: pass
        self.log("[6/6] Setup terminado.")

    def iniciar_servidor_final(self, provider, token):
        """Inicia el servidor asegurando que el CWD sea el directorio de configuración."""
        if self.servidor_proceso:
            subprocess.run(f"taskkill /F /T /PID {self.servidor_proceso.pid}", shell=True, capture_output=True)

        self.liberar_puerto(54009)

        def run():
            env = os.environ.copy()
            env["OPENCODE_SERVER_PASSWORD"] = token if token else "marte123"

            if token:
                self.log(f"[*] Autenticando en {provider}...")
                cmd_login = f"opencode providers login --provider {provider}"
                p_login = subprocess.Popen(cmd_login, shell=True, stdin=subprocess.PIPE,
                                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                           text=True, cwd=self.config_dir)
                p_login.communicate(input=token)

            self.log("[*] Iniciando servidor en puerto 54009...")
            self.servidor_proceso = subprocess.Popen(
                "opencode serve --port 54009",
                shell=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                text=True, env=env, cwd=self.config_dir, bufsize=1
            )

            self.lbl_status.config(text="ONLINE", fg=self.verde_marte)

            for line in iter(self.servidor_proceso.stdout.readline, ""):
                self.log(f" [SRV] {line.strip()}")

            self.lbl_status.config(text="OFFLINE", fg="red")

        threading.Thread(target=run, daemon=True).start()

    def cerrar_todo(self):
        """Cierra la aplicación y mata los subprocesos."""
        if self.servidor_proceso:
            subprocess.run(f"taskkill /F /T /PID {self.servidor_proceso.pid}", shell=True, capture_output=True)
        self.root.destroy()
        sys.exit(0)

if __name__ == "__main__":
    app = PanelControlMarciano()
    app.root.mainloop()
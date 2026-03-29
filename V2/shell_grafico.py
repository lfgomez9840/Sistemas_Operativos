import tkinter as tk
import subprocess
import webbrowser
import os
import shutil
from datetime import datetime

# ---------- FUNCIONES ----------

def mostrar_error(mensaje):
    error_win = tk.Toplevel(ventana)
    error_win.title("Error")
    error_win.geometry("320x160")
    error_win.configure(bg="#2c3e50")
    error_win.resizable(False, False)

    tk.Label(
        error_win,
        text=mensaje,
        wraplength=280,
        justify="center",
        bg="#2c3e50",
        fg="white",
        font=("Helvetica", 10)
    ).pack(pady=20)

    tk.Button(
        error_win,
        text="OK",
        command=error_win.destroy,
        bg="#e74c3c",
        fg="white",
        width=10
    ).pack(pady=5)

# ---------- ACCIONES ----------

def abrir_navegador():
    navegadores = ["google-chrome", "firefox-esr", "firefox"]

    for nav in navegadores:
        if shutil.which(nav):
            subprocess.Popen([nav, "https://www.google.com"])
            return

    webbrowser.open("https://www.google.com")

def abrir_editor():
    editores = ["pluma", "mousepad", "gedit", "xed"]

    for editor in editores:
        if shutil.which(editor):
            subprocess.Popen([editor])
            return

    mostrar_error("No se encontró un editor de texto instalado.\n\nInstala pluma, gedit o mousepad.")

def abrir_terminal():
    terminales = ["mate-terminal", "xfce4-terminal", "gnome-terminal", "x-terminal-emulator"]

    for term in terminales:
        if shutil.which(term):
            subprocess.Popen([term])
            return

    mostrar_error("No se encontró una terminal disponible.")

def abrir_carpeta():
    ruta = os.path.join(os.getcwd(), "sistema_educativo")

    if os.path.exists(ruta):
        subprocess.Popen(["xdg-open", ruta])
    else:
        mostrar_error("Primero debes ejecutar el script:\n./crear_estructura.sh")

def actualizar_reloj():
    hora = datetime.now().strftime("%H:%M:%S")
    lbl_reloj.config(text=hora)
    ventana.after(1000, actualizar_reloj)

def salir():
    ventana.destroy()

# ---------- VENTANA ----------

ventana = tk.Tk()
ventana.title("Parrot OS - Shell Pro")
ventana.geometry("520x500")
ventana.configure(bg="#1e272e")
ventana.resizable(False, False)

# ---------- TÍTULOS ----------

tk.Label(
    ventana,
    text="SISTEMA OPERATIVO PERSONALIZADO",
    font=("Helvetica", 15, "bold"),
    bg="#1e272e",
    fg="#00cec9"
).pack(pady=15)

tk.Label(
    ventana,
    text="Parrot OS - Taller SO",
    font=("Helvetica", 11),
    bg="#1e272e",
    fg="white"
).pack()

# ---------- RELOJ ----------

lbl_reloj = tk.Label(
    ventana,
    font=("Helvetica", 20, "bold"),
    bg="#1e272e",
    fg="#f1c40f"
)
lbl_reloj.pack(pady=10)

actualizar_reloj()

# ---------- BOTONES ----------

frame = tk.Frame(ventana, bg="#1e272e")
frame.pack(pady=20)

btn_style = {
    "font": ("Helvetica", 12, "bold"),
    "width": 24,
    "height": 2,
    "bd": 0,
    "cursor": "hand2",
    "fg": "white"
}

tk.Button(frame, text="🌐 Navegador Web", bg="#0984e3", command=abrir_navegador, **btn_style).pack(pady=8)
tk.Button(frame, text="📝 Editor de Texto", bg="#6c5ce7", command=abrir_editor, **btn_style).pack(pady=8)
tk.Button(frame, text="💻 Terminal", bg="#e17055", command=abrir_terminal, **btn_style).pack(pady=8)
tk.Button(frame, text="📁 Abrir Sistema", bg="#00b894", command=abrir_carpeta, **btn_style).pack(pady=8)

# ---------- BOTÓN SALIR ----------

tk.Button(
    ventana,
    text="SALIR",
    font=("Helvetica", 11, "bold"),
    bg="#d63031",
    fg="white",
    width=12,
    command=salir
).pack(pady=20)

ventana.mainloop()

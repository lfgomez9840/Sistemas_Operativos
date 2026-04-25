
import tkinter as tk
from tkinter import messagebox, scrolledtext
import os
import platform
import psutil
import subprocess
import shutil

class MiniSO:
    def __init__(self, root):
        self.root = root
        self.root.title("Mini Sistema Operativo Educativo - Uniremington")
        self.root.geometry("450x550")
        self.root.configure(bg="#f4f4f9")

        # Header con estilo
        header_frame = tk.Frame(root, bg="#003366", height=80)
        header_frame.pack(fill="x")
        tk.Label(header_frame, text="MINI SISTEMA OPERATIVO", font=("Arial", 16, "bold"), bg="#003366", fg="white").pack(pady=20)

        # Contenedor de botones
        btn_frame = tk.Frame(root, bg="#f4f4f9")
        btn_frame.pack(expand=True)

        options = [
            ("📁 Explorador de Archivos", self.abrir_explorador),
            ("⚙️ Gestión de Procesos", self.abrir_procesos),
            ("💻 Shell Educativa", self.abrir_shell),
            ("ℹ️ Información del Sistema", self.abrir_info)
        ]

        for text, cmd in options:
            btn = tk.Button(btn_frame, text=text, width=30, height=2, font=("Arial", 10), 
                           bg="white", relief="ridge", command=cmd)
            btn.pack(pady=10)
            btn.bind("<Enter>", lambda e, b=btn: b.configure(bg="#e0e0e0"))
            btn.bind("<Leave>", lambda e, b=btn: b.configure(bg="white"))

        tk.Label(root, text="Uniremington - Proyecto Final", bg="#f4f4f9", fg="gray").pack(side="bottom", pady=10)

    def abrir_explorador(self):
        v = tk.Toplevel(self.root)
        v.title("Explorador")
        v.geometry("500x400")

        path_label = tk.Label(v, text=os.getcwd(), fg="blue", font=("Arial", 8))
        path_label.pack()

        lb = tk.Listbox(v, width=70, height=15)
        lb.pack(padx=10, pady=5)

        def update():
            lb.delete(0, tk.END)
            path_label.config(text=os.getcwd())
            items = os.listdir(".")
            if not items: lb.insert(tk.END, "Carpeta vacía")
            for i in items:
                prefix = "[DIR] " if os.path.isdir(i) else "[FILE] "
                lb.insert(tk.END, prefix + i)

        f = tk.Frame(v)
        f.pack()
        tk.Button(f, text="Refrescar", command=update).pack(side="left", padx=5)
        tk.Button(f, text="Atrás (..)", command=lambda: [os.chdir(".."), update()]).pack(side="left")
        update()

    def abrir_procesos(self):
        v = tk.Toplevel(self.root)
        v.title("Procesos")
        lb = tk.Listbox(v, width=80, height=18, font=("Courier", 9))
        lb.pack(padx=10, pady=10)

        def load():
            lb.delete(0, tk.END)
            for p in psutil.process_iter(['pid', 'name']):
                lb.insert(tk.END, f"PID: {p.info['pid']:<8} | Nombre: {p.info['name']}")

        def kill():
            try:
                line = lb.get(lb.curselection())
                pid = int(line.split(":")[1].split("|")[0].strip())
                psutil.Process(pid).terminate()
                messagebox.showinfo("OK", "Proceso terminado")
                load()
            except: messagebox.showwarning("!", "Seleccione un proceso")

        tk.Button(v, text="Actualizar", command=load).pack(side="left", padx=10)
        tk.Button(v, text="Finalizar", bg="red", fg="white", command=kill).pack(side="right", padx=10)
        load()

    def abrir_shell(self):
        v = tk.Toplevel(self.root)
        v.title("Shell")
        v.configure(bg="black")

        out = scrolledtext.ScrolledText(v, width=70, height=15, bg="black", fg="#00FF00")
        out.pack(pady=5)

        ent = tk.Entry(v, width=70, bg="#222", fg="white", insertbackground="white")
        ent.pack(pady=5)

        def run(e=None):
            cmd = ent.get()
            out.insert(tk.END, f"\n> {cmd}\n")
            try:
                res = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT)
                out.insert(tk.END, res.decode('latin-1'))
            except Exception as ex:
                out.insert(tk.END, f"Error: {ex}\n")
            ent.delete(0, tk.END)
            out.see(tk.END)

        ent.bind("<Return>", run)
        tk.Button(v, text="Ejecutar", command=run).pack()

    def abrir_info(self):
        v = tk.Toplevel(self.root)
        v.title("Info")
        user = os.environ.get('USERNAME') or os.environ.get('USER')
        _, _, free = shutil.disk_usage("/")
        txt = f"Usuario: {user}\nSO: {platform.system()}\nVersión: {platform.version()}\nEspacio Libre: {free // (2**30)} GB"
        tk.Label(v, text=txt, font=("Arial", 12), padx=30, pady=30).pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = MiniSO(root)
    root.mainloop()

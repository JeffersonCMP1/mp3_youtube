import os
import threading
import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import ttk
import yt_dlp
import webbrowser

# -------------------------
# FUNCIONES
# -------------------------

def seleccionar_carpeta():
    carpeta = filedialog.askdirectory()
    if carpeta:
        entry_carpeta.delete(0, tk.END)
        entry_carpeta.insert(0, carpeta)

def actualizar_progreso(d):
    if d['status'] == 'downloading':
        porcentaje = d.get('_percent_str', '0%').replace('%', '').strip()
        try:
            progress_bar['value'] = float(porcentaje)
        except:
            pass
        label_estado.config(text="⬇️ Descargando...")

    elif d['status'] == 'finished':
        label_estado.config(text="🎧 Convirtiendo a MP3...")

def obtener_info(url):
    try:
        with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
            info = ydl.extract_info(url, download=False)
            titulo = info.get('title', 'Sin título')
            label_titulo.config(text=f"🎵 {titulo}")
    except:
        label_titulo.config(text="No se pudo obtener información")

def iniciar_descarga():
    url = entry_url.get()
    carpeta = entry_carpeta.get()

    if not url:
        messagebox.showerror("Error", "Ingresa una URL")
        return

    if not carpeta:
        messagebox.showerror("Error", "Selecciona una carpeta")
        return

    threading.Thread(target=descargar, args=(url, carpeta), daemon=True).start()

def descargar(url, carpeta):
    try:
        progress_bar['value'] = 0

        ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': os.path.join(carpeta, '%(title)s.%(ext)s'),
            'progress_hooks': [actualizar_progreso],
            'noplaylist': True,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        label_estado.config(text="✅ Descarga completada")
        messagebox.showinfo("Éxito", "Descarga completada")

    except Exception as e:
        label_estado.config(text="❌ Error")
        messagebox.showerror("Error", str(e))

def abrir_github():
    webbrowser.open("https://github.com/JeffersonCMP1/")

def abrir_linkedin():
    webbrowser.open("https://www.linkedin.com/in/jefferson-cristhian-mamani-pacori/")

# -------------------------
# UI
# -------------------------

root = tk.Tk()
root.title("🎧 Descargador MP3 YouTube")
root.geometry("600x420")
root.config(bg="#1e1e2f")

# Estilo barra
style = ttk.Style()
style.theme_use('default')
style.configure("TProgressbar", thickness=20)

# Iconos
try:
    github_icon = tk.PhotoImage(file="github.png")
    github_icon = github_icon.subsample(20, 20)
except:
    github_icon = None

try:
    linkedin_icon = tk.PhotoImage(file="linkedin.png")
    linkedin_icon = linkedin_icon.subsample(20, 20)
except:
    linkedin_icon = None

# -------------------------
# COMPONENTES
# -------------------------

tk.Label(root, text="Descargador de Audio YouTube",
         font=("Arial", 16, "bold"),
         bg="#1e1e2f", fg="white").pack(pady=10)

# URL
frame_url = tk.Frame(root, bg="#1e1e2f")
frame_url.pack(pady=5)

tk.Label(frame_url, text="URL:",
         bg="#1e1e2f", fg="white").pack(side="left")

entry_url = tk.Entry(frame_url, width=50)
entry_url.pack(side="left", padx=5)

tk.Button(frame_url, text="Buscar info",
          command=lambda: obtener_info(entry_url.get()),
          bg="#444", fg="white").pack(side="left")

# Título
label_titulo = tk.Label(root, text="",
                        bg="#1e1e2f", fg="#00ffcc",
                        font=("Arial", 10))
label_titulo.pack()

# Carpeta
frame_carpeta = tk.Frame(root, bg="#1e1e2f")
frame_carpeta.pack(pady=10)

entry_carpeta = tk.Entry(frame_carpeta, width=40)
entry_carpeta.pack(side="left", padx=5)

tk.Button(frame_carpeta, text="📁",
          command=seleccionar_carpeta).pack(side="left")

# Botón descargar
tk.Button(root, text="⬇️ DESCARGAR",
          command=iniciar_descarga,
          bg="#2ecc71", fg="white",
          font=("Arial", 12, "bold"),
          width=20).pack(pady=10)

# Barra de progreso
progress_bar = ttk.Progressbar(root, orient="horizontal",
                               length=400, mode="determinate")
progress_bar.pack(pady=10)

# Estado
label_estado = tk.Label(root, text="Esperando...",
                        bg="#1e1e2f", fg="white")
label_estado.pack()

# -------------------------
# FOOTER
# -------------------------

frame_footer = tk.Frame(root, bg="#1e1e2f")
frame_footer.pack(pady=15)

tk.Label(frame_footer, text="Sígueme:",
         bg="#1e1e2f", fg="white").pack(side="left", padx=5)

# GitHub
if github_icon:
    tk.Button(frame_footer, image=github_icon,
              command=abrir_github,
              bg="#1e1e2f", bd=0).pack(side="left")
else:
    tk.Button(frame_footer, text="🐙 GitHub",
              command=abrir_github,
              bg="#333", fg="white").pack(side="left")

# LinkedIn
if linkedin_icon:
    tk.Button(frame_footer, image=linkedin_icon,
              command=abrir_linkedin,
              bg="#1e1e2f", bd=0).pack(side="left", padx=5)
else:
    tk.Button(frame_footer, text="💼 LinkedIn",
              command=abrir_linkedin,
              bg="#0A66C2", fg="white").pack(side="left", padx=5)

# -------------------------
root.mainloop()
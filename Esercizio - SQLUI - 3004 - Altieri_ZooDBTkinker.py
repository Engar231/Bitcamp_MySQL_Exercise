import sqlite3
from PIL import Image, ImageTk 
import tkinter as tk
from tkinter import messagebox, ttk
import datetime

# Connessione al DB
DB_PATH = "altieri_zoo.db"

# Funzione per connettersi al DB
def conn_db():
    return sqlite3.connect(DB_PATH)

# Funzione per visualizzare gli animali
def mostra_animali():
    conn = conn_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Animale")
    rows = cursor.fetchall()
    conn.close()
    
    lista_animali.delete(*lista_animali.get_children())
    for row in rows:
        lista_animali.insert("", "end", values=row)

# Funzione per inserire un nuovo animale
def inserisci_animale():
    nome = entry_nome.get().capitalize()
    colore = entry_colore.get().capitalize()
    data = entry_data.get()
    specie = entry_specie.get().capitalize()
    settore = entry_settore.get()
    
    if not all([nome, colore, data, specie, settore]):
        messagebox.showerror("Errore", "Tutti i campi sono obbligatori")
        return

    try:
        conn = conn_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Animale (nome, colore, data, specani, settani) VALUES (?, ?, ?, ?, ?)",
            (nome, colore, data, specie, settore)
        )
        conn.commit()
        conn.close()

        mostra_animali()
        salva_log(f"Inserito animale: {nome}, {colore}, {data}, {specie}, {settore}")
        messagebox.showinfo("Successo", "Animale inserito con successo")
    except Exception as e:
        messagebox.showerror("Errore DB", str(e))

# Funzione per salvare il log delle operazioni
def salva_log(messaggio):
    with open("log_operazioni.txt", "a") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {messaggio}\n")

# Costruzione GUI
root = tk.Tk()
root.title("Zoo Manager 🐾")
root.geometry("900x500")

# Aggiunta immagine (sfondo o intestazione decorativa)
img = Image.open("bitcamplogo.jpg")
img = img.resize((250, 50))  # adatta alla larghezza della finestra
bg = ImageTk.PhotoImage(img)

# Aggiungi questo alla fine della costruzione GUI, prima di root.mainloop()
frame_footer = tk.Frame(root)
frame_footer.pack(side="bottom", fill="x")  # occupa tutto lo spazio in basso

label_img = tk.Label(frame_footer, image=bg)
label_img.image = bg  # evita garbage collection
label_img.pack(side="left", padx=0, pady=0)

# Frame principale sinistra (inserimento)
frame_sinistra = tk.Frame(root, padx=20)
frame_sinistra.pack(side="left", fill="y")
# Frame principale sinistra (inserimento)
frame_sinistra = tk.Frame(root, padx=20)
frame_sinistra.pack(side="left", fill="y")

tk.Label(frame_sinistra, text="Nome").grid(row=0, column=0, sticky="w")
entry_nome = tk.Entry(frame_sinistra)
entry_nome.grid(row=0, column=1)

tk.Label(frame_sinistra, text="Colore").grid(row=1, column=0, sticky="w")
entry_colore = tk.Entry(frame_sinistra)
entry_colore.grid(row=1, column=1)

tk.Label(frame_sinistra, text="Data (YYYY)").grid(row=2, column=0, sticky="w")
entry_data = tk.Entry(frame_sinistra)
entry_data.grid(row=2, column=1)

tk.Label(frame_sinistra, text="Specie").grid(row=3, column=0, sticky="w")
entry_specie = tk.Entry(frame_sinistra)
entry_specie.grid(row=3, column=1)

tk.Label(frame_sinistra, text="Settore").grid(row=4, column=0, sticky="w")
entry_settore = tk.Entry(frame_sinistra)
entry_settore.grid(row=4, column=1)

btn_inserisci = tk.Button(frame_sinistra, text="➕ Inserisci Animale", command=inserisci_animale)
btn_inserisci.grid(row=5, column=0, columnspan=2, pady=10)

btn_mostra = tk.Button(frame_sinistra, text="👁️ Mostra Tutti", command=mostra_animali)
btn_mostra.grid(row=6, column=0, columnspan=2, pady=5)

# Frame destra (visualizzazione)
frame_destra = tk.Frame(root)
frame_destra.pack(side="right", fill="both", expand=True)

cols = ("Nome", "Colore", "Data", "Specie", "Settore")
lista_animali = ttk.Treeview(frame_destra, columns=cols, show="headings", height=20)

for col in cols:
    lista_animali.heading(col, text=col)
    lista_animali.column(col, width=100)

lista_animali.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()

import sqlite3
import tkinter as tk
from tkinter import ttk #versione aggiornata e morderna
from PIL import Image, ImageTk 
from tkinter import messagebox, ttk
import datetime

# 1. Connessione al database (creazione se non esiste)
conn = sqlite3.connect("altieri_calcio.db")
cursor = conn.cursor()

# 2. Creazione delle tabelle

# Ruolo
cursor.execute('''
CREATE TABLE IF NOT EXISTS Ruolo (
    nome TEXT PRIMARY KEY,
    descrizione TEXT NOT NULL
)
''')

# Categoria
cursor.execute('''
CREATE TABLE IF NOT EXISTS Categoria (
    nome TEXT PRIMARY KEY,
    etamin INTEGER NOT NULL,
    etamax INTEGER NOT NULL
)
''')

# Giocatore
cursor.execute('''
CREATE TABLE IF NOT EXISTS Giocatore (
    cf VARCHAR(16) PRIMARY KEY,
    nome TEXT NOT NULL,
    cognome TEXT NOT NULL,
    eta INTEGER NOT NULL,
    telefono TEXT NOT NULL,
    indirizzo TEXT NOT NULL,
    ruolo TEXT NOT NULL,
    FOREIGN KEY (ruolo) REFERENCES Ruolo(nome)
)
''')

# Giocare
cursor.execute('''
CREATE TABLE IF NOT EXISTS Giocare (
    cfgioc VARCHAR(16),
    nomecat TEXT,
    PRIMARY KEY (cfgioc, nomecat),
    FOREIGN KEY (cfgioc) REFERENCES Giocatore(cf),
    FOREIGN KEY (nomecat) REFERENCES Categoria(nome)           
)
''')

print("🎉 Database 'altieri_calcio.db' creato correttamente!")

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
for riga in cursor.fetchall():
    print(riga[0])

# Commit e chiusura
conn.commit()
conn.close()



# Connessione al database esistente
conn = sqlite3.connect("altieri_calcio.db")
cursor = conn.cursor()

# 1. Inserimento Ruoli
ruoli = [
    ("Portiere", "ultimo difensore della porta"),
    ("Terzino sinistro", "difensore laterale alla Maldini"),
    ("Difensore centrale", "schierato al centro della difesa"),
    ("Attaccante", "il bomber che la butta dentro! ma dentro a chi?")
]

#Se dovesse dare errore, mettere in commento la parte sotto con #
#cursor.executemany("insert into Ruolo (nome, descrizione) values (?, ?)", ruoli)#execute many perché i ruoli sono tanti
#quindi la macchina capisce che deve farlo più volte l'inserimento del ruolo

#TIPS chatgpt per il controllo inserimento, 1 conta quanto record ci sono nella tabella
cursor.execute("SELECT COUNT(*) FROM Ruolo")
if cursor.fetchone()[0] == 0:#Inserisce i dati se la tabella è vuota, se è 0 vuota, allora lo fa inserire.
    cursor.executemany("INSERT INTO Ruolo (nome, descrizione) VALUES (?, ?)", ruoli)#Inserisci i ruoli solo se non ne esiste già uno
'''
# Ruoli
cursor.execute("select * from Ruolo")#* vuol dire che li prende tutto e cicla
for r in cursor.fetchall():#Fetchhall, estrai tutto quello che c'è dalla quarry in eseguzione
   print(r)
'''

conn.commit()
conn.close()

# Connessione al database esistente
conn = sqlite3.connect("altieri_calcio.db")
cursor = conn.cursor()

# 2. Inserimento categoria
categoria = [
    ("Serie A", 16, 45),
    ("Serie B", 16, 45),
    ("Serie C", 16, 45),
    ("Champions League", 14, 40),
    ("Coppia Italia", 18, 44)
]
#TIPS chatgpt per il controllo inserimento, 1 conta quanto record ci sono nella tabella
cursor.execute("SELECT COUNT(*) FROM Categoria")
if cursor.fetchone()[0] == 0:#Inserisce i dati se la tabella è vuota, se è 0 vuota, allora lo fa inserire.
    cursor.executemany("INSERT INTO Categoria (nome, etamin,etamax) VALUES (?,?, ?)", categoria)#Inserisci i ruoli solo se non ne esiste già uno
'''
#Rispetto a prima abbiamo aggiunto un ? dopo la virgola e ovviamente, messo eta min ed etamax 
#presi dalla console sopra, ovviamente
#cursor.executemany("insert into Categoria (nome, etamin, etamax) values (?, ?, ?)" ,  categoria)
cursor.execute("select * from Categoria")#* vuol dire che li prende tutto e cicla
#cursor.execute("select nome from Categoria order by etamin desc")#* vuol dire che li prende tutto e cicla
#al posto di nome posso riportare * o un altra chiave della categoria
#cursor.execute("select nome from Categoria where etamin > 14") 
#cursor.execute("select nome from Categoria where etamax = 45") 
#Così mostra solo quelli sopra i 14, where indica la condizione.
#cursor.execute("select nome from Categoria where nome like 'Serie%' ") 
'''
#Possiamo anche mettere %A% per vedere tutte quelle che hanno la A dentro
for r in cursor.fetchall():#Fetchhall, estrai tutto quello che c'è dalla quarry in eseguzione
    print(r)

conn.commit()
conn.close()

conn = sqlite3.connect("altieri_calcio.db")
cursor = conn.cursor()

# 3. Inserimento giocatore
giocatore = [
    ("CAD541S5KK123LKI", "Pippo", "Gattuso", 33,"123", "Via D'amelio", "Attaccante"),
    ("CAD541S5KK1654KI", "Ivan", "Pirlo", 45, "332", "Via Viuzza", "Difensore centrale"),
    ("CAD541S5KK1GGKI", "Ghe", "Puffy", 44, "310", "Via Torri", "Portiere"),
    ("CAD541S5KK124LL", "Zacharya", "Del Piero", 14, "355", "Via Ulivetto", "Terzino sinistro"),
    ("RSSMRA85T10A562S", "Mario", "Rossi", 28, "3201234567", "Via Roma 10, Milano", "Portiere"),
    ("VRDLGI90C20F205X", "Luigi", "Verdi", 24, "3897654321", "Via Verdi 5, Napoli", "Difensore centrale"),
    ("BNCLRA78A41H501Z", "Laura", "Bianchi", 30, "3319876543", "Corso Italia 22, Firenze", "Terzino sinistro"),
    ("FRNGPP92B30C351K", "Giuseppe", "Ferrari", 41, "3471122334", "Via Torino 3, Torino", "Attaccante"),
    ("MLLSFN80D15E783Q", "Stefania", "Melli", 27, "3285566778", "Piazza Duomo 1, Bologna", "Difensore centrale")
    ]
#TIPS chatgpt per il controllo inserimento, 1 conta quanto record ci sono nella tabella
cursor.execute("SELECT COUNT(*) FROM Giocatore")
if cursor.fetchone()[0] == 0:#Inserisce i dati se la tabella è vuota, se è 0 vuota, allora lo fa inserire.
    cursor.executemany("INSERT INTO Giocatore (cf, nome, cognome, eta, telefono, indirizzo, ruolo) values (?,?,?,?,?, ?, ?)", giocatore)
#Inserisci i ruoli solo se non ne esiste già uno
'''
cursor.execute("select * from Giocatore")#* vuol dire che li prende tutto e cicla
#Pluto=[]
#Pippo=("CAD541S5KK134GG", "ZacK", "Ronaldinho", "16", "377", "Via San Benedetto", "Terzino sinistro")
#cursor.executemany("insert into Giocatore (cf, nome, cognome, eta, telefono, indirizzo, ruolo) values (?,?,?,?,?, ?, ?)", giocatore)
#cursor.execute("insert into Giocatore (cf, nome, cognome, eta, telefono, indirizzo, ruolo) values (?,?,?,?,?, ?, ?)", giocatore) #Cos'ì vediamo Pippo
#cursor.execute("select * from Giocatore")#* vuol dire che li prende tutto e cicla
#cursor.execute("select cognome, ruolo from Giocatore where eta > 18 order by cognome") così vediamo quelli over 18 e in ordine di cognome
#cursor.execute("select count(cognome) as numGiocatori from Giocatore group by ruolo") #così conta i cognomi e AS crea un alias, e li mettiamo in ordine di ruolo
'''
for r in cursor.fetchall():#Fetchhall, estrai tutto quello che c'è dalla quarry in eseguzione
   print(r)
#    Pluto.append(r)

conn.commit()
conn.close()
#print(Pluto) #questo per creare una lista a fine tutto

# 4. Inserimento giocare 
conn = sqlite3.connect("altieri_calcio.db")
cursor = conn.cursor()

# 4. Inserimento giocare
giocare = [
    ("RSSMRA85T10A562S", "Serie A"),
    ("VRDLGI90C20F205X", "Serie B"),
    ("BNCLRA78A41H501Z", "Serie B"),
    ("FRNGPP92B30C351K", "Serie C"),
    ("MLLSFN80D15E783Q", "Serie A"),
    ("RSSMRA85T10A562S", "Champions League"),
]  # questa chiave usa i dati già presenti sopra

#TIPS chatgpt per il controllo inserimento, 1 conta quanto record ci sono nella tabella
cursor.execute("SELECT COUNT(*) FROM Giocare")
if cursor.fetchone()[0] == 0:#Inserisce i dati se la tabella è vuota, se è 0 vuota, allora lo fa inserire.
    cursor.executemany("INSERT INTO Giocare (cfgioc, nomecat) values (?,?)", giocare)#Inserisci i ruoli solo se non ne esiste già uno
'''
cursor.execute("select * from Giocare")#* vuol dire che li prende tutto e cicla
#cursor.execute("INSERT INTO Giocatore (cf, nome, cognome, eta, telefono, indirizzo, ruolo) VALUES (?, ?, ?, ?, ?, ?, ?)",
#            ("123456789abcdefg", "Mario", "Rossi", 16, "1234567890", "Via Roma", "Attaccante")) #così aggiungo un giocatore nel giocare
#cursor.executemany("insert into Giocare (cfgioc, nomecat) values (?,?)", giocare)
#cursor.execute("select * from Giocare")
for r in cursor.fetchall():#Fetchhall, estrai tutto quello che c'è dalla quarry in eseguzione
    print(r)
'''
cursor.execute("SELECT g.nome, g.cognome, g.eta, c.nome, c.etamax FROM (Giocare AS k JOIN Giocatore AS g ON k.cfgioc = g.cf) JOIN Categoria AS c ON k.nomecat = c.nome")
for a in cursor.fetchall():
    print(a)

#Chiusura
conn.commit()
conn.close()


# Connessione al DB
DB_PATH = "altieri_calcio.db"
ruoli = ["Portiere", "Terzino sinistro", "Difensore centrale", "Attaccante"] #Così non devo riprenderli

# Funzione per connettersi al DB
def conn_db():
    return sqlite3.connect(DB_PATH)

# Funzione per visualizzare i giocatori
def mostra_giocatori():
    conn = conn_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Giocatore")
    rows = cursor.fetchall()
    conn.close()
    
    lista_giocatori.delete(*lista_giocatori.get_children())
    for row in rows:
        lista_giocatori.insert("", "end", values=row)

# Funzione per visualizzare i giocatori
def mostra_campionato():
    conn = conn_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Categoria")
    rows = cursor.fetchall()
    conn.close()
    
    lista_giocatori.delete(*lista_giocatori.get_children())
    for row in rows:
        lista_giocatori.insert("", "end", values=row)

# Funzione per inserire un nuovo giocatore
def inserisci_giocatore():
    cf = entry_cf.get().upper() #tutto maiuscolo
    nome = entry_nome.get().capitalize()#primo lettera maiuscola
    cognome = entry_cognome.get().capitalize()#prima lettera maiuscola
    eta = entry_eta.get()
    telefono = entry_telefono.get()
    indirizzo = entry_indirizzo.get().title()#ogni iniziale con la maiuscola
    ruolo = entry_ruolo.get()
    
    if not all([cf, nome, cognome, eta, telefono, indirizzo, ruolo]):
        messagebox.showerror("Errore", "Tutti i campi sono obbligatori")
        return

    try:
        conn = conn_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO Giocatore (cf,nome, cognome, eta, telefono, indirizzo, ruolo) values (?,?, ?,?,?,?,?)",
            (cf, nome, cognome, eta, telefono, indirizzo, ruolo)
        )
        conn.commit()
        conn.close()

        mostra_giocatori()
        salva_log(f"Inserito Giocatore: Codice Fiscale {cf}, Nome e Cognome: {nome}, {cognome}, Età :{eta}, Tel: {telefono}, Indirizzo: {indirizzo}, Ruolo : {ruolo}")
        messagebox.showinfo("Successo", "Giocatore inserito con successo")
    except Exception as e:
        messagebox.showerror("Errore DB", str(e))

# Funzione per salvare il log delle operazioni
def salva_log(messaggio):
    with open("log_operazioni_Calcio.txt", "a") as f:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{timestamp}] {messaggio}\n")

# Costruzione GUI
root = tk.Tk()
root.title("Altieri Calcio ⚽")
root.geometry("900x500")

style=ttk.Style()
style.theme_use("clam") #Possiamo provare alt,default,classic

# Aggiunta immagine (sfondo o intestazione decorativa)
try:
    img = Image.open("bitcamplogo.jpg")
    img = img.resize((250, 50))  # Resize image to fit the window
    bg = ImageTk.PhotoImage(img)
except FileNotFoundError:
    print("Immagine non trovata, usa un'altra immagine.")
    bg = None

# Aggiungi questo alla fine della costruzione GUI, prima di root.mainloop()
frame_footer = ttk.Frame(root)
frame_footer.pack(side="bottom", fill="x")  # occupa tutto lo spazio in basso

label_img = ttk.Label(frame_footer, image=bg)
label_img.image = bg  # evita garbage collection
label_img.pack(side="left", padx=0, pady=0)

# Frame principale sinistra (inserimento)
frame_sinistra = tk.Frame(root, padx=20)
frame_sinistra.pack(side="left", fill="y")

ttk.Label(frame_sinistra, text="Codice Fiscale").grid(row=0, column=0, sticky="w")
entry_cf = ttk.Entry(frame_sinistra)
entry_cf.grid(row=0, column=1)

ttk.Label(frame_sinistra, text="Nome").grid(row=1, column=0, sticky="w")
entry_nome = ttk.Entry(frame_sinistra)
entry_nome.grid(row=1, column=1)

ttk.Label(frame_sinistra, text="Cognome").grid(row=2, column=0, sticky="w")
entry_cognome = ttk.Entry(frame_sinistra)
entry_cognome.grid(row=2, column=1)

ttk.Label(frame_sinistra, text="Età").grid(row=3, column=0, sticky="w")
entry_eta = ttk.Entry(frame_sinistra)
entry_eta.grid(row=3, column=1)

ttk.Label(frame_sinistra, text="Telefono").grid(row=4, column=0, sticky="w")
entry_telefono = ttk.Entry(frame_sinistra)
entry_telefono.grid(row=4, column=1)

ttk.Label(frame_sinistra, text="Indirizzo").grid(row=5, column=0, sticky="w")
entry_indirizzo = ttk.Entry(frame_sinistra)
entry_indirizzo.grid(row=5, column=1)

ttk.Label(frame_sinistra, text="Ruolo").grid(row=6, column=0, sticky="w")
entry_ruolo = ttk.Combobox(frame_sinistra, values=ruoli) #Così creiamo menù a tendina per selezionare i ruoli
entry_ruolo.grid(row=6, column=1)

btn_inserisci = ttk.Button(frame_sinistra, text="➕ Inserisci Giocatore", command=inserisci_giocatore)
btn_inserisci.grid(row=7, column=0, columnspan=2, pady=10)

btn_mostra = ttk.Button(frame_sinistra, text="👁️ Mostra Tutti", command=mostra_giocatori)
btn_mostra.grid(row=8, column=0, columnspan=2, pady=5)

btn_mostra_cat = ttk.Button(frame_sinistra, text="📋 Mostra Categorie", command=mostra_campionato)
btn_mostra_cat.grid(row=9, column=0, columnspan=2, pady=5)

# Frame destra (visualizzazione)
frame_destra = ttk.Frame(root)
frame_destra.pack(side="right", fill="both", expand=True)

cols = ("Codice Fiscale","Nome", "Cognome","Età", "Telefono", "Indirizzo", "Ruolo")
lista_giocatori = ttk.Treeview(frame_destra, columns=cols, show="headings", height=20)

for col in cols:
    lista_giocatori.heading(col, text=col)
    lista_giocatori.column(col, width=100)

lista_giocatori.pack(fill="both", expand=True, padx=10, pady=10)

# Frame destra (visualizzazione per categorie)
frame_destra_cat = ttk.Frame(root)
frame_destra_cat.pack(side="right", fill="both", expand=True)

cols_cat = ("Nome", "Età Minima", "Età Massima")
lista_categoria = ttk.Treeview(frame_destra_cat, columns=cols_cat, show="headings", height=10)

for col in cols_cat:
    lista_categoria.heading(col, text=col)
    lista_categoria.column(col, width=100)

lista_categoria.pack(fill="both", expand=True, padx=10, pady=10)

root.mainloop()

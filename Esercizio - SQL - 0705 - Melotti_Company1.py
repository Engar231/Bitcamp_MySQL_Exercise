import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

percorsofile = r"C:\Users\Calfi\Desktop\Python BitCamp\Python\MelottyCompany.txt"

'''
🔹 STEP 1: "Abbiamo creato un archivio digitale per gestire progetti e persone"
Abbiamo costruito un programma che:

Tiene traccia dei dipendenti.

Tiene traccia dei progetti.

Sa chi lavora a cosa.

Sa in quale fase è ogni progetto.

Può essere usato con un’interfaccia grafica, tipo una “finestra con bottoni e tabelle”.

🔹 STEP 2: "Abbiamo costruito una specie di database dietro le quinte"
Come se fosse un Excel avanzato ma invisibile, il programma crea dei “fogli”:

Uno per i dipendenti (con nome, cognome e titolo).

Uno per i progetti.

Uno per le attività.

E poi altri “fogli” che collegano chi lavora a cosa.

Questi “fogli” vivono dentro un file chiamato MelottyCompany.db.

🔹 STEP 3: "Ci abbiamo messo dentro dei dati di esempio"
Per poter testare se tutto funziona, abbiamo inserito:

5 dipendenti.

8 progetti.

5 fasi di progetto (Analisi, Sviluppo, ecc.).

8 attività.

E tutte le relazioni (es: “Marco lavora al progetto 1”).

🔹 STEP 4: "Abbiamo costruito una finestra (interfaccia) per usare tutto facilmente"
Chi apre il programma, vede:

Un menu a sinistra con pulsanti come “Dipendenti”, “Progetti”, “Attività”...

Una tabella a destra che cambia in base a cosa premi.

Ad esempio:

Se clicchi “Dipendenti”, vedi l’elenco di tutti.

Se clicchi “Progetti”, vedi tutti i progetti.

🔹 STEP 5: "Puoi aggiungere o rimuovere cose"
Ci sono sezioni per:

Aggiungere un nuovo dipendente.

Inserire un nuovo progetto.

Dire che “Giulia è coinvolta in un’attività”.

O anche rimuovere una persona dal sistema.

Il tutto compilando dei campi tipo “nome”, “titolo”, ecc.

🔹 STEP 6: "Abbiamo messo anche un filtro per cercare per titolo"
C’è una tendina (ComboBox) che ti fa vedere tutti i titoli presenti, tipo:

Ingegnere

Project Manager

Analista

Se scegli “Project Manager”, il programma ti fa vedere solo i dipendenti con quel titolo.

🔹 STEP 7: "Ogni operazione viene scritta in un file di log"
Ogni volta che qualcuno aggiunge o toglie qualcosa, il programma scrive:

Che operazione è stata fatta

A che ora e giorno

Chi è stato aggiunto o rimosso

Questo serve per tenere traccia di tutto quello che succede, in un file .txt.

🔹 STEP 8: "Tutto questo funziona senza internet, solo sul tuo computer"
Il programma funziona anche se non sei collegato.

Tutti i dati vengono salvati localmente.

È fatto con Python ma si può usare come una normale app.

🧩 In breve: COSA FA QUESTO PROGRAMMA?
Una specie di mini-gestionale per azienda, fatto in casa.
Permette di vedere, aggiungere, togliere e cercare informazioni su:

Dipendenti

Progetti

Attività

Chi fa cosa e quando.
'''

def crea_db(): #Creiamo il database e lo connettiamo al DB dando un nome.
    conn = sqlite3.connect('MelottyCompany.db')
    c = conn.cursor()

    #creo la tabella dipendenti
    c.execute('''
        CREATE TABLE IF NOT EXISTS Dipendenti(
            matricola INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cognome TEXT NOT NULL,
            titolo TEXT NOT NULL
            )
            ''')
    
    #creo la tabella fasi
    c.execute('''
        CREATE TABLE IF NOT EXISTS Fasi (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descrizione TEXT NOT NULL
            )
    ''')

    #creo la tabella progetti
    c.execute('''
        CREATE TABLE IF NOT EXISTS Progetti (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            descrizione TEXT NOT NULL,
            projectManager INTEGER NOT NULL,
            FOREIGN KEY(projectManager) REFERENCES Dipendenti(matricola)
            )
    ''')

    #creo la tabella attività
    c.execute('''
        CREATE TABLE IF NOT EXISTS Attivita (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            descrizione TEXT NOT NULL,
            fase INTEGER NOT NULL,
            coordinatore INTEGER NOT NULL,
            FOREIGN KEY(fase) REFERENCES Fasi(id),
            FOREIGN KEY(coordinatore) REFERENCES Dipendenti(matricola)
            )
    ''')

    #creo la tabella consultare
    c.execute('''
        CREATE TABLE IF NOT EXISTS Consultare (
            matricolaDipendente INTEGER,
            idAttivita INTEGER,
            PRIMARY KEY(matricolaDipendente, idAttivita),
            FOREIGN KEY(matricolaDipendente) REFERENCES Dipendenti(matricola),
            FOREIGN KEY(idAttivita) REFERENCES Attivita(id)
            )
            ''')
    
    #creo la tabella informare
    c.execute('''
        CREATE TABLE IF NOT EXISTS Informare (
            matricolaDipendente INTEGER,
            idAttivita INTEGER,
            PRIMARY KEY(matricolaDipendente, idAttivita),
            FOREIGN KEY(matricolaDipendente) REFERENCES Dipendenti(matricola),
            FOREIGN KEY(idAttivita) REFERENCES Attivita(id)
            )
            ''')
    
    #creo la tabella operare
    c.execute('''
        CREATE TABLE IF NOT EXISTS Operare (
            matricolaDipendente INTEGER,
            idAttivita INTEGER,
            PRIMARY KEY(matricolaDipendente, idAttivita),
            FOREIGN KEY(matricolaDipendente) REFERENCES Dipendenti(matricola),
            FOREIGN KEY(idAttivita) REFERENCES Attivita(id)
            )
            ''')
    
    #creo la tabella lavorare
    c.execute('''
        CREATE TABLE IF NOT EXISTS Lavorare (
            matricolaDipendente INTEGER,
            idProgetto INTEGER,
            PRIMARY KEY(matricolaDipendente, idProgetto),
            FOREIGN KEY(matricolaDipendente) REFERENCES Dipendenti(matricola),
            FOREIGN KEY(idProgetto) REFERENCES Progetti(id)
            )
            ''')
    
#creo la tabella svolgere
    c.execute('''
        CREATE TABLE IF NOT EXISTS Svolgere (
            idProgetto INTEGER,
            idFase INTEGER,
            PRIMARY KEY(idProgetto, idFase),
            FOREIGN KEY(idProgetto) REFERENCES Progetti(id),
            FOREIGN KEY(idFase) REFERENCES Fasi(id)
            )
            ''')

def apertura_file_testo():#Definiamo la funziona per aprire un file e creare un file di testo.
    try:#Il blocco try serve per tentare l'esecuzione di un codice che potrebbe generare un errore (un'eccezione). Se l'errore si verifica, il controllo passa al blocco except.
        with open(percorsofile, "a", encoding= "utf-8") as file: 
#Il parametro "a" specifica che il file deve essere aperto in modalità append, ovvero aggiungendo i dati alla fine del file senza sovrascrivere il contenuto esistente.
#assicura che il file venga trattato con la codifica UTF-8, che è una codifica di caratteri molto comune e supporta molti simboli e lingue.
            file.write("\n\n-----NUOVA SESSIONE-----\n")
            data_ora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#La funzione strftime formatta la data e l'ora come stringa secondo il formato specificato. In questo caso, la data sarà nel formato "anno-mese-giorno ora:minuti:secondi"
            file.write(data_ora)
#Scrive nel file la stringa della data e ora appena creata, che indica il momento esatto in cui viene avviata la nuova sessione.
    except FileNotFoundError:
            print("Percorso file errato")

def scrittura_file(op):
#Questa funzione è progettata per scrivere nel file di testo un'operazione eseguita, con l'inclusione della data e dell'ora in cui è avvenuta.
    try:
        with open (percorsofile, "a", encoding= "utf-8") as file:                 
            data_ora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"\n\n[{data_ora}] Operazione eseguita: {op}")
#Scrive nel file una nuova riga che contiene la data e ora in cui l'operazione è stata eseguita, seguita dal messaggio "Operazione eseguita: " e dal parametro op. 
# Questo parametro (op) sembra essere una stringa che descrive l'operazione eseguita (ad esempio, "Inserimento dati" o "Cancellazione record").
    except FileNotFoundError:
        print("Percorso file errato")
#Se il percorso del file non esiste o non può essere trovato, Python solleverà un'eccezione FileNotFoundError. 
# In questo caso, il programma gestisce l'errore stampando il messaggio "Percorso file errato".

def inserimento_dati():
    conn = sqlite3.connect('MelottyCompany.db')
    c = conn.cursor()

    # Inserimento dati nella tabella Dipendenti
    dipendenti_data = [
        ('Anna', 'Rossi', 'Ingegnere'),
        ('Luca', 'Bianchi', 'Analista'),
        ('Maria', 'Verdi', 'Project Manager'),
        ('Marco', 'Neri', 'Tester'),
        ('Giulia', 'Gialli', 'Sviluppatore')
    ]
    c.executemany("INSERT OR IGNORE INTO Dipendenti (nome, cognome, titolo) VALUES (?, ?, ?)", dipendenti_data)
    
    # Inserimento dati nella tabella Fasi
    fasi_data = [
        ('Analisi', 'Analisi dei requisiti'),
        ('Progettazione', 'Definizione dell\'architettura'),
        ('Sviluppo', 'Implementazione delle funzionalità'),
        ('Test', 'Verifica del funzionamento'),
        ('Rilascio', 'Distribuzione del prodotto')
    ]
    c.executemany("INSERT OR IGNORE INTO Fasi (nome, descrizione) VALUES (?, ?)", fasi_data)
    
    conn.commit()
    conn.close()
    
    conn = sqlite3.connect('MelottyCompany.db')
    c = conn.cursor()
    
    # Recupero le chiavi generate per utilizzarle nelle FK
    c.execute("SELECT matricola FROM Dipendenti")
    dipendenti_ids = [row[0] for row in c.fetchall()]
    
    c.execute("SELECT id FROM Fasi")
    fasi_ids = [row[0] for row in c.fetchall()]
    print("\n**********Tabella Dipendenti***********")
    #verifico che abbia realmente fatto tutto, sia in fasi che in dipendenti
    c.execute("SELECT * FROM Dipendenti")
    for a in c.fetchall():
        print(a)
    print("\n**********Tabella Fasi***********")
    c.execute("SELECT * FROM Fasi")
    for a in c.fetchall():
        print(a)
    
    # Inserimento dati nella tabella Progetti
    progetti_data = [
        ('Sviluppo gestionale interno', dipendenti_ids[2]),
        ('App mobile clienti', dipendenti_ids[4]),
        ('Integrazione CRM', dipendenti_ids[3]),
        ('Sito istituzionale', dipendenti_ids[4]),
        ('Automazione processi', dipendenti_ids[0]),
        ('Data Warehouse', dipendenti_ids[0]),
        ('Dashboard KPI', dipendenti_ids[2]),
        ('Sistema ticketing', dipendenti_ids[1])
    ]
    c.executemany("INSERT OR IGNORE INTO Progetti (descrizione, projectManager) VALUES (?, ?)", progetti_data)
    
    conn.commit()
    
    # Recupero gli ID dei progetti
    c.execute("SELECT id FROM Progetti")
    progetti_ids = [row[0] for row in c.fetchall()]
    
    # Inserimento dati nella tabella Attivita
    attivita_data = [
        ('Analisi funzionale', 'Analisi dettagliata requisiti', fasi_ids[0], dipendenti_ids[0]),
        ('Progettazione DB', 'Schema ER e logico', fasi_ids[1], dipendenti_ids[1]),
        ('Implementazione API', 'Creazione endpoint', fasi_ids[2], dipendenti_ids[4]),
        ('Unit test', 'Test automatici unitari', fasi_ids[3], dipendenti_ids[3]),
        ('Deploy', 'Distribuzione su ambiente cloud', fasi_ids[4], dipendenti_ids[2]),
        ('Prototipo UI', 'Mockup interfacce', fasi_ids[1], dipendenti_ids[1]),
        ('Validazione', 'Convalida finale con cliente', fasi_ids[3], dipendenti_ids[0]),
        ('Training', 'Formazione agli utenti', fasi_ids[4], dipendenti_ids[3])
    ]
    c.executemany("INSERT OR IGNORE INTO Attivita (nome, descrizione, fase, coordinatore) VALUES (?, ?, ?, ?)", attivita_data)
    
    conn.commit()
    
    # Recupero gli ID delle attività
    c.execute("SELECT id FROM Attivita")
    attivita_ids = [row[0] for row in c.fetchall()]
    
    # Inserimento dati per Consultare
    consultare_data = [
        (dipendenti_ids[0], attivita_ids[0]),
        (dipendenti_ids[1], attivita_ids[1]),
        (dipendenti_ids[2], attivita_ids[2]),
        (dipendenti_ids[3], attivita_ids[3]),
        (dipendenti_ids[4], attivita_ids[4]),
        (dipendenti_ids[0], attivita_ids[5]),
        (dipendenti_ids[1], attivita_ids[6]),
        (dipendenti_ids[2], attivita_ids[7])
    ]
    c.executemany("INSERT OR IGNORE INTO Consultare VALUES (?, ?)", consultare_data)
    
    # Inserimento dati per Informare
    informare_data = [
        (dipendenti_ids[0], attivita_ids[1]),
        (dipendenti_ids[1], attivita_ids[2]),
        (dipendenti_ids[2], attivita_ids[3]),
        (dipendenti_ids[3], attivita_ids[4]),
        (dipendenti_ids[4], attivita_ids[5]),
        (dipendenti_ids[0], attivita_ids[6]),
        (dipendenti_ids[1], attivita_ids[7]),
        (dipendenti_ids[2], attivita_ids[0])
    ]
    c.executemany("INSERT OR IGNORE INTO Informare VALUES (?, ?)", informare_data)
    
    # Inserimento dati per Operare
    operare_data = [
        (dipendenti_ids[0], attivita_ids[2]),
        (dipendenti_ids[1], attivita_ids[3]),
        (dipendenti_ids[2], attivita_ids[4]),
        (dipendenti_ids[3], attivita_ids[5]),
        (dipendenti_ids[4], attivita_ids[6]),
        (dipendenti_ids[0], attivita_ids[7]),
        (dipendenti_ids[1], attivita_ids[0]),
        (dipendenti_ids[2], attivita_ids[1])
    ]
    c.executemany("INSERT OR IGNORE INTO Operare VALUES (?, ?)", operare_data)
    
    # Inserimento dati per Lavorare
    lavorare_data = [
        (dipendenti_ids[0], progetti_ids[0]),
        (dipendenti_ids[1], progetti_ids[1]),
        (dipendenti_ids[2], progetti_ids[2]),
        (dipendenti_ids[3], progetti_ids[3]),
        (dipendenti_ids[4], progetti_ids[4]),
        (dipendenti_ids[0], progetti_ids[5]),
        (dipendenti_ids[1], progetti_ids[6]),
        (dipendenti_ids[2], progetti_ids[7])
    ]
    c.executemany("INSERT OR IGNORE INTO Lavorare VALUES (?, ?)", lavorare_data)
    
    # Inserimento dati per Svolgere
    svolgere_data = [
        (progetti_ids[0], fasi_ids[0]),
        (progetti_ids[1], fasi_ids[1]),
        (progetti_ids[2], fasi_ids[2]),
        (progetti_ids[3], fasi_ids[3]),
        (progetti_ids[4], fasi_ids[4]),
        (progetti_ids[5], fasi_ids[0]),
        (progetti_ids[6], fasi_ids[1]),
        (progetti_ids[7], fasi_ids[2])
    ]
    c.executemany("INSERT OR IGNORE INTO Svolgere VALUES (?, ?)", svolgere_data)
    
    print("\n**********Tabella Progetti***********")
    c.execute("SELECT * FROM Progetti")
    for a in c.fetchall():
        print(a) 

    print("\n**********Tabella Attivita***********")
    c.execute("SELECT * FROM Attivita")
    for a in c.fetchall():
        print(a)

    conn.commit()
    conn.close()

#Questa funzione sembra essere progettata per creare una "treeview" (probabilmente un widget di interfaccia grafica) 
def crea_treview_dipendenti(parent, righe): 
#Quindi, parent rappresenta il contenitore o la finestra principale in cui vengono visualizzati i dati. 
# Per esempio, potrebbe essere la finestra principale di un'applicazione, una finestra di dialogo, o un altro componente che contiene un "treeview" o una tabella di dipendenti.
    if righe and isinstance(righe[0], tuple):
#La condizione if righe verifica che la lista righe non sia vuota (ovvero che contenga almeno un elemento).
#La funzione isinstance verifica se il primo elemento della lista righe (righe[0]) è una tupla. 
# La funzione restituisce True se il primo elemento è una tupla e False in caso contrario. 
# Questo suggerisce che le righe siano strutturate come tuple (ad esempio, una tupla per ogni dipendente contenente informazioni come nome, ruolo, ecc.).
#usiamo la tupla per facilitare la lettura e per una sincronia migliore con treeview, senza dovremmo chiarire il perché di ogni dato
        altezza = len(righe)
#altezza rappresenta le righe dell'UI
#Se la condizione dell'if è vera, significa che la lista righe non è vuota e contiene almeno una tupla. 
# In tal caso, viene calcolata la lunghezza della lista righe (cioè il numero di righe nella lista) e il risultato viene assegnato alla variabile altezza.
    else:
#Se la condizione dell'if non è vera (cioè, se la lista righe è vuota o se il primo elemento non è una tupla), eseguirà il codice all'interno del blocco else.
        altezza = 1
#In questo caso, l'altezza viene impostata a 1, che probabilmente rappresenta un caso di fallback, 
# come se ci fosse solo un singolo elemento da visualizzare, o se la lista righe non contiene dati strutturati correttamente.

    def ordina_per(colonna):
        # Inverti ordine attuale per la colonna selezionata
        ordini[colonna] = not ordini[colonna] 
        #Ogni volta che si clicca su una colonna, l'ordine di ordinamento (ascendente/descendente)
        # viene invertito per quella colonna, usando il dizionario ordini[colonna].
        # Ordina le righe in base alla colonna selezionata
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Le righe vengono ordinate in base alla colonna selezionata tramite sorted(). La funzione lambda x: x[colonne.index(colonna)] 
        # recupera il valore della colonna selezionata per ordinare.
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Dopo aver ordinato le righe, il Treeview viene svuotato usando tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            quantita = riga[3]
            scorta_minima = riga[4]
        # Inserisce la riga nel Treeview, aggiungendo un tag se la quantità è inferiore alla scorta minima
            if quantita < scorta_minima:
            #Se la quantità è inferiore alla scorta minima, viene aggiunto un tag 'sotto_scorta' alla riga.
                tree.insert('', tk.END, values=riga, tags=('sotto_scorta',))
            #'sotto_scorta' per colorare la riga di rosso se la quantità è inferiore alla scorta minima (background='indianred1').
            else:
                tree.insert('', tk.END, values=riga)
        # Configura il tag 'sotto_scorta' per colorare la riga di rosso
        tree.tag_configure('sotto_scorta', background='indianred1') #Colore Indianred1

    # Configura lo stile per il Treeview
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("ID","NOME","COGNOME","TITOLO")

    # Crea il Treeview
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    # parent si mette se si vuole finestra o contenitore, columns è per le colonne, e si specifica che deve seguire la colonne.
    # "headings", eviti la visualizzazione della prima colonna (indice predefinito) che viene automaticamente creata, e mostri invece solo le colonne specificate nel parametro columns.
    # Imposta il numero di righe visibili nel Treeview. Il parametro altezza dovrebbe essere una variabile che definisce il numero di righe da mostrare. 
    # Se il numero di righe nel Treeview è maggiore di questo valore, verranno mostrati dei cursori per scorrere.
    #"extended" consente di selezionare più righe contemporaneamente tenendo premuto il tasto Shift o Ctrl.

    # Dizionario per gestire l'ordinamento delle colonne
    ordini = {col: False for col in colonne}

    # Configura le intestazioni e la larghezza delle colonne
    for colonna in colonne:
        #Questa parte è importante: evita il classico errore di late binding nelle lambda, catturando il valore corrente di colonna. 
        # Serve a fare in modo che il comando di ordinamento venga assegnato correttamente a ogni intestazione.
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)  # Larghezza predefinita, se volessi usarla per tutte le colonne
        if colonna == "ID":
            tree.column(colonna, width=50, anchor=tk.CENTER)
        elif colonna == "NOME":
            tree.column(colonna, width=170, anchor=tk.W)
        elif colonna == "COGNOME":
            tree.column(colonna, width=170, anchor=tk.W)
        elif colonna == "TITOLO":
            tree.column(colonna, width=80, anchor=tk.W)

    # Inserisci le righe
    for riga in righe:
        tree.insert('', tk.END, values=riga)

    # Restituisci il Treeview configurato
    return tree

def crea_treview_progetti(parent, righe): 
    if righe and isinstance(righe[0], tuple):
        altezza = len(righe)
    else:
        altezza = 1

    def ordina_per(colonna):
        # Inverti ordine attuale
        ordini[colonna] = not ordini[colonna]
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            quantita = riga[3]
            scorta_minima = riga[4]
            if quantita < scorta_minima:
                tree.insert('', tk.END, values=riga, tags=('sotto_scorta',))
            else:
                tree.insert('', tk.END, values=riga)
        tree.tag_configure('sotto_scorta', background='indianred1')
        
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("ID","DESCRIZIONE", "PROJECT MANAGER")
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    ordini = {col: False for col in colonne}
    for colonna in colonne:
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)
        if colonna == "ID":
            tree.column(colonna, width=50, anchor=tk.CENTER)
        elif colonna == "DESCRIZIONE":
            tree.column(colonna, width=300, anchor=tk.W)
        elif colonna == "PROJECT MANAGER":
            tree.column(colonna, width=200, anchor=tk.W)
    for riga in righe:
        tree.insert('', tk.END, values=riga)
    return tree

def crea_treview_fasi(parent, righe): 
    if righe and isinstance(righe[0], tuple):
        altezza = len(righe)
    else:
        altezza = 1

    def ordina_per(colonna):
        # Inverti ordine attuale
        ordini[colonna] = not ordini[colonna]
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            quantita = riga[3]
            scorta_minima = riga[4]
            if quantita < scorta_minima:
                tree.insert('', tk.END, values=riga, tags=('sotto_scorta',))
            else:
                tree.insert('', tk.END, values=riga)
        tree.tag_configure('sotto_scorta', background='indianred1')
        
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("ID","NOME", "DESCRIZIONE")
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    ordini = {col: False for col in colonne}
    for colonna in colonne:
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)
        if colonna == "ID":
            tree.column(colonna, width=50, anchor=tk.CENTER)
        elif colonna == "NOME":
            tree.column(colonna, width=200, anchor=tk.W)
        elif colonna == "DESCRIZIONE":
            tree.column(colonna, width=400, anchor=tk.W)
    for riga in righe:
        tree.insert('', tk.END, values=riga)
    return tree

def crea_treview_attivita(parent, righe): 
    if righe and isinstance(righe[0], tuple):
        altezza = len(righe)
    else:
        altezza = 1

    def ordina_per(colonna):
        # Inverti ordine attuale
        ordini[colonna] = not ordini[colonna]
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            tree.insert('', tk.END, values=riga)

        
    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("ID","NOME","DESCRIZIONE","FASE","COORDINATORE")
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    ordini = {col: False for col in colonne}
    for colonna in colonne:
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)
        if colonna == "ID":
            tree.column(colonna, width=50, anchor=tk.CENTER)
        elif colonna == "NOME":
            tree.column(colonna, width=150, anchor=tk.W)
        elif colonna == "DESCRIZIONE":
            tree.column(colonna, width=250, anchor=tk.W)
        elif colonna == "FASE":
            tree.column(colonna, width=150, anchor=tk.W)
        elif colonna == "COORDINATORE":
            tree.column(colonna, width=150, anchor=tk.W)
    for riga in righe:
        tree.insert('', tk.END, values=riga)
    return tree

def crea_treview_MatrAtt(parent, righe): 
    if righe and isinstance(righe[0], tuple):
        altezza = 2
    else:
        altezza = 1

    def ordina_per(colonna):
        # Inverti ordine attuale
        ordini[colonna] = not ordini[colonna]
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            tree.insert('', tk.END, values=riga)

    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("MATRICOLA DIPENDENTE", "ID ATTIVITA'")
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    ordini = {col: False for col in colonne}
    for colonna in colonne:
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)
        if colonna == "MATRICOLA DIPENDENTE":
            tree.column(colonna, width=200, anchor=tk.CENTER)
        elif colonna == "ID ATTIVITA'":
            tree.column(colonna, width=200, anchor=tk.CENTER)
    for riga in righe:
        tree.insert('', tk.END, values=riga)
    return tree

def crea_treview_lavorare(parent, righe): 
    if righe and isinstance(righe[0], tuple):
        altezza = 2
    else:
        altezza = 1

    def ordina_per(colonna):
        # Inverti ordine attuale
        ordini[colonna] = not ordini[colonna]
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            tree.insert('', tk.END, values=riga)

    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("MATRICOLA DIPENDENTE", "ID PROGETTO")
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    ordini = {col: False for col in colonne}
    for colonna in colonne:
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)
        if colonna == "MATRICOLA DIPENDENTE":
            tree.column(colonna, width=200, anchor=tk.CENTER)
        elif colonna == "ID PROGETTO":
            tree.column(colonna, width=200, anchor=tk.CENTER)
    for riga in righe:
        tree.insert('', tk.END, values=riga)
    return tree

def crea_treview_svolgere(parent, righe): 
    if righe and isinstance(righe[0], tuple):
        altezza = 2
    else:
        altezza = 1

    def ordina_per(colonna):
        # Inverti ordine attuale
        ordini[colonna] = not ordini[colonna]
        righe_ordinate = sorted(righe, key=lambda x: x[colonne.index(colonna)], reverse=ordini[colonna])
        # Svuota treeview
        for r in tree.get_children():
            tree.delete(r)
        # Ricarica ordinato
        for riga in righe_ordinate:
            tree.insert('', tk.END, values=riga)

    style = ttk.Style()
    style.theme_use("default")
    style.configure("Treeview.Heading", background="lightcyan4", foreground="white", font=('Arial', 10, 'bold'))
    colonne = ("ID PROGETTO", "ID FASE")
    tree = ttk.Treeview(parent, columns=colonne, show="headings", height=altezza, selectmode="extended")
    ordini = {col: False for col in colonne}
    for colonna in colonne:
        tree.heading(colonna, text=colonna.capitalize(), command=lambda c=colonna: ordina_per(c))
        #tree.column(colonna, width=130)
        if colonna == "ID PROGETTO":
            tree.column(colonna, width=200, anchor=tk.CENTER)
        elif colonna == "ID FASE":
            tree.column(colonna, width=200, anchor=tk.CENTER)
    for riga in righe:
        tree.insert('', tk.END, values=riga)
    return tree

def visualizza_dipendenti(finestra_tabelle_dx):
    for widget in finestra_tabelle_dx.winfo_children():
        widget.destroy()

    tk.Label(finestra_tabelle_dx, text = "Elenco DIPENDENTI:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 0, column=0, pady=(15,5), sticky="w")

    # ComboBox per filtrare per titolo
    titoli = recupera_titolo_dip()
    combo = ttk.Combobox(finestra_tabelle_dx, values=["Tutti"] + titoli, state="readonly", width=30)
    combo.grid(row=1, column=0, sticky="w", pady=(0, 10))
    combo.set("Tutti")

    # Funzione per filtrare i dipendenti
    def filtra_dipendenti(_):
        titolo_sel = combo.get()
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        if titolo_sel == "Tutti":
            cursor.execute('SELECT * FROM Dipendenti')
        else:
            cursor.execute('SELECT * FROM Dipendenti WHERE titolo = ?', (titolo_sel,))
        righe = cursor.fetchall()
        conn.close()
        for r in tree.get_children():
            tree.delete(r)
        for riga in righe:
            tree.insert('', tk.END, values=riga)

    combo.bind("<<ComboboxSelected>>", filtra_dipendenti)

    # Carica tutti i dipendenti all'inizio
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM Dipendenti')
    righe = cursor.fetchall()
    conn.close()

    tree = crea_treview_dipendenti(finestra_tabelle_dx, righe)
    tree.grid(row=2, column=0)


def visualizza(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    finestra_bottoni_sx = tk.Frame(frame_principale, padx=30, pady=10, bg = "grey80")
    finestra_bottoni_sx.grid(row=0, column =0, sticky="ns")
    finestra_tabelle_dx = tk.Frame(frame_principale, padx=30, pady=0, bg = "grey80")
    finestra_tabelle_dx.grid(row=0, column =1, sticky="nsew")

    def visualizza_dipendenti():
        for widget in finestra_tabelle_dx.winfo_children():
            widget.destroy()
        tk.Label(finestra_tabelle_dx, text = "Elenco DIPENDENTI:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 0, column=0, pady=(15,20), sticky="w")
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Dipendenti')
        righe = cursor.fetchall()
        conn.close()
        tree = crea_treview_dipendenti(finestra_tabelle_dx, righe)
        tree.grid(row=1, column=0)

    def visualizza_progetti():
        for widget in finestra_tabelle_dx.winfo_children():
            widget.destroy()
        tk.Label(finestra_tabelle_dx, text = "Elenco PROGETTI:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 0, column=0, pady=(15,20), sticky="w")
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Progetti')
        righe = cursor.fetchall()
        conn.close()
        tree = crea_treview_progetti(finestra_tabelle_dx, righe)
        tree.grid(row=1, column=0)

    def visualizza_fasi():
        for widget in finestra_tabelle_dx.winfo_children():
            widget.destroy()
        tk.Label(finestra_tabelle_dx, text = "Elenco FASI:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 0, column=0, pady=(15,20), sticky="w")
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Fasi')
        righe = cursor.fetchall()
        conn.close()
        tree = crea_treview_fasi(finestra_tabelle_dx, righe)
        tree.grid(row=1, column=0)

    def visualizza_attivita():
        for widget in finestra_tabelle_dx.winfo_children():
            widget.destroy()
        tk.Label(finestra_tabelle_dx, text = "Elenco ATTIVITA':", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 0, column=0, pady=(15,20), sticky="w")
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Attivita')
        righe = cursor.fetchall()
        conn.close()
        tree = crea_treview_attivita(finestra_tabelle_dx, righe)
        tree.grid(row=1, column=0)

    def visualizza_relazioni():
        for widget in finestra_tabelle_dx.winfo_children():
            widget.destroy()

        def visualizza_consultare():
            tk.Label(finestra_tabelle_dx, text = "Elenco Consultazioni:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 0, column=0, columnspan=2, pady=(5,0), sticky="w")
            conn = sqlite3.connect('MelottyCompany.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Consultare')
            righe = cursor.fetchall()
            conn.close()
            scrollbar = tk.Scrollbar(finestra_tabelle_dx, orient="vertical")
            scrollbar.grid(row=1, column=1, sticky="ns")
            tree = crea_treview_MatrAtt(finestra_tabelle_dx, righe)
            tree.grid(row=1, column=0, sticky="w")
            tree.config(yscrollcommand=scrollbar.set)
            scrollbar.config(command=tree.yview)

        def visualizza_informare():
            tk.Label(finestra_tabelle_dx, text = "Elenco Informativa:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 2, column=0, columnspan=2, pady=(5,0), sticky="w")
            conn = sqlite3.connect('MelottyCompany.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Informare')
            righe = cursor.fetchall()
            conn.close()
            scrollbar = tk.Scrollbar(finestra_tabelle_dx, orient="vertical")
            scrollbar.grid(row=3, column=1, sticky="ns")
            tree = crea_treview_MatrAtt(finestra_tabelle_dx, righe)
            tree.grid(row=3, column=0, sticky="w")
            tree.config(yscrollcommand=scrollbar.set)
            scrollbar.config(command=tree.yview)

        def visualizza_operare():
            tk.Label(finestra_tabelle_dx, text = "Elenco Operatività:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 4, column=0, columnspan=2, pady=(5,0), sticky="w")
            conn = sqlite3.connect('MelottyCompany.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Operare')
            righe = cursor.fetchall()
            conn.close()
            scrollbar = tk.Scrollbar(finestra_tabelle_dx, orient="vertical")
            scrollbar.grid(row=5, column=1, sticky="ns")
            tree = crea_treview_MatrAtt(finestra_tabelle_dx, righe)
            tree.grid(row=5, column=0, sticky="w")
            tree.config(yscrollcommand=scrollbar.set)
            scrollbar.config(command=tree.yview)
        
        def visualizza_lavorare():
            tk.Label(finestra_tabelle_dx, text = "Elenco Lavoro:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 6, column=0, columnspan=2, pady=(5,0), sticky="w")
            conn = sqlite3.connect('MelottyCompany.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Lavorare')
            righe = cursor.fetchall()
            conn.close()
            scrollbar = tk.Scrollbar(finestra_tabelle_dx, orient="vertical")
            scrollbar.grid(row=7, column=1, sticky="ns")
            tree = crea_treview_MatrAtt(finestra_tabelle_dx, righe)
            tree.grid(row=7, column=0, sticky="w")
            tree.config(yscrollcommand=scrollbar.set)
            scrollbar.config(command=tree.yview)

        def visualizza_svolgere():
            tk.Label(finestra_tabelle_dx, text = "Elenco Svolgimento:", bg = "grey80", font = ("Segoe UI", 11, "bold")).grid(row = 8, column=0, columnspan=2, pady=(5,0), sticky="w")
            conn = sqlite3.connect('MelottyCompany.db')
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM Svolgere')
            righe = cursor.fetchall()
            conn.close()
            scrollbar = tk.Scrollbar(finestra_tabelle_dx, orient="vertical")
            scrollbar.grid(row=9, column=1, sticky="ns")
            tree = crea_treview_MatrAtt(finestra_tabelle_dx, righe)
            tree.grid(row=9, column=0, sticky="w")
            tree.config(yscrollcommand=scrollbar.set)
            scrollbar.config(command=tree.yview)

        visualizza_consultare()
        visualizza_informare()
        visualizza_operare()
        visualizza_lavorare()
        visualizza_svolgere()

    tk.Label(finestra_bottoni_sx, text = "Visualizza:", bg = "grey80", font = ("Courier New", 13)).grid(row = 0, column=0, padx=(10,20), pady=(20,20), sticky="w")
    tk.Button(finestra_bottoni_sx,  text = "Dipendenti", command=visualizza_dipendenti, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 13, "bold"), fg = "white").grid(row = 1, column=0, padx = 10, pady=15)
    tk.Button(finestra_bottoni_sx,  text = "Progetti", command=visualizza_progetti, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 13, "bold"), fg = "white").grid(row = 2, column=0, padx = 10, pady=15)
    tk.Button(finestra_bottoni_sx,  text = "Fasi", command=visualizza_fasi, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 13, "bold"), fg = "white").grid(row = 3, column=0, padx = 10, pady=15)
    tk.Button(finestra_bottoni_sx,  text = "Attività", command = visualizza_attivita, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 13, "bold"), fg = "white").grid(row = 4, column=0, padx = 10, pady=15)
    tk.Button(finestra_bottoni_sx,  text = "Relazioni", command = visualizza_relazioni, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 13, "bold"), fg = "white").grid(row = 5, column=0, padx = 10, pady=15)

def aggiungi_dipendente_db(nome, cognome, titolo, frame_principale):
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO Dipendenti (nome, cognome, titolo)
    VALUES ( ?, ?, ?)
    ''', (nome, cognome, titolo))
    conn.commit()
    cod_matr = cursor.lastrowid   
    messagebox.showinfo("Salvataggio", f"{nome} {cognome} aggiunto con successo!\nMatricola: {cod_matr}")
    conn.close()
    visualizza(frame_principale)
    op= "Aggiunta dipendente"
    scrittura_file(op)

def aggiungi_dipendente(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Dipendente", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    label_nome= tk.Label(frame_aggiungi, text = "Nome", bg = "grey80", font = ("Courier New", 11))
    label_nome.grid(row = 0, column=0, padx=(20,20), pady=(20,8), sticky="w")
    entry_nome = tk.Entry(frame_aggiungi, width = 20, font = ("Courier New", 11))
    entry_nome.grid(row=0, column=1,padx=(20,20), pady=(8,8))
    label_cognome = tk.Label(frame_aggiungi, text = "Cognome", bg = "grey80", font = ("Courier New", 11))
    label_cognome.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    entry_cognome = tk.Entry(frame_aggiungi, width = 20, font = ("Courier New", 11))
    entry_cognome.grid(row=1, column=1,padx=(20,20), pady=(8,8))
    label_titolo = tk.Label(frame_aggiungi, text = "Titolo", bg = "grey80", font = ("Courier New", 11))
    label_titolo.grid(row = 2, column=0,padx=(20,20), pady=(8,8),sticky="w")
    entry_titolo = tk.Entry(frame_aggiungi, width = 20, font = ("Courier New", 11))
    entry_titolo.grid(row=2, column=1,padx=(20,20), pady=(8,8))

    def salva():
        nome = entry_nome.get().strip().title()
        cognome = entry_cognome.get().strip().title()
        titolo = entry_titolo.get().strip().title()
        if nome and cognome and titolo:
            aggiungi_dipendente_db(nome, cognome, titolo, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 3, column=0, columnspan=2, padx = 10, pady=20)

def recupera_matr_dip():
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT matricola FROM Dipendenti')
    matr = cursor.fetchall()
    conn.close()
    return matr

def recupera_titolo_dip():
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT DISTINCT(titolo) FROM Dipendenti')
    titoli_riga = cursor.fetchall()
    for ti in titoli_riga:
        print(type(ti))
    titoli = [t[0] for t in titoli_riga]
    print(titoli)
    conn.close()
    return titoli

def recupera_matr_dip_pm():
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT matricola FROM Dipendenti WHERE titolo = ?', ("Project Manager",))
    matr = cursor.fetchall()
    conn.close()
    return matr

def recupera_id_fasi():
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM Fasi')
    ids = cursor.fetchall()
    conn.close()
    return ids

def recupera_id_progetti():
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM Progetti')
    ids = cursor.fetchall()
    conn.close()
    return ids

def recupera_id_attivita():
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT id FROM Attivita')
    ids = cursor.fetchall()
    conn.close()
    return ids

def rimuovi_dipendente_db(matr, frame_principale):
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('SELECT nome, cognome FROM Dipendenti WHERE matricola = ?', (matr,))
    dati = cursor.fetchone()
    nome, cognome = dati
    cursor.execute('DELETE FROM Dipendenti WHERE matricola = ?', (matr,))
    conn.commit()
    messagebox.showinfo("Rimozione", f"{nome} {cognome} rimosso con successo!\nMatricola: {matr}")
    conn.close()
    visualizza(frame_principale)
    op= "Rimozione dipendente"
    scrittura_file(op)

def rimuovi_dipendente(frame_principale):

    def mostra_dipendente(_):
        matr_dip = combo_matr.get().strip()
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Dipendenti WHERE matricola = ?', (matr_dip,))
        dati_dip = cursor.fetchall()
        conn.close()
        for widget in frame_tree.winfo_children():
            widget.destroy()
        tree = crea_treview_dipendenti(frame_tree, dati_dip)
        tree.pack()

    def salva():
        matr = combo_matr.get().strip()
        if matr:
            rimuovi_dipendente_db(matr, frame_principale)
        else:
            messagebox.showwarning("Errore", "Nessuna matricola selezionata!")

    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_rimuovi = tk.LabelFrame(frame_principale, text="Rimuovi Dipendente", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_rimuovi.pack()
    frame_tree = tk.Label(frame_principale, padx=30, pady=30, bg = "grey80")
    frame_tree.pack(padx = 20, pady = 35)
    matricole = recupera_matr_dip()
    label_matr= tk.Label(frame_rimuovi, text = "Scegli matricola dipendente", bg = "grey80", font = ("Courier New", 12))
    label_matr.grid(row = 0, column=0, padx = 10, pady = 10, sticky="w")
    combo_matr = ttk.Combobox(frame_rimuovi, values= sorted(matricole), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 1, column=0, padx = 10, pady = 10, sticky="w")
    combo_matr.set("Inserisci matricola")
    combo_matr.bind("<<ComboboxSelected>>", mostra_dipendente)
    tk.Button(frame_rimuovi,  text = "Conferma",command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 13, "bold"), fg = "white").grid(row = 2, column=0, padx = 10, pady=20)

def aggiungi_fasi_db(nome, descrizione, frame_principale):
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO Fasi (nome, descrizione)
    VALUES ( ?, ?)
    ''', (nome, descrizione))
    conn.commit()
    cod_id = cursor.lastrowid   
    messagebox.showinfo("Salvataggio", f"{nome} aggiunto con successo!\nID: {cod_id}")
    conn.close()
    visualizza(frame_principale)
    op= "Aggiunta fase"
    scrittura_file(op)

def aggiungi_fasi(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Fase", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    label_nome= tk.Label(frame_aggiungi, text = "Nome", bg = "grey80", font = ("Courier New", 11))
    label_nome.grid(row = 0, column=0, padx=(20,20), pady=(20,8), sticky="w")
    entry_nome = tk.Entry(frame_aggiungi, width = 30, font = ("Courier New", 11))
    entry_nome.grid(row=0, column=1,padx=(20,20), pady=(8,8), sticky="w")
    label_descrizione = tk.Label(frame_aggiungi, text = "Descrizione", bg = "grey80", font = ("Courier New", 11))
    label_descrizione.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    entry_descrizione = tk.Entry(frame_aggiungi, width = 50, font = ("Courier New", 11))
    entry_descrizione.grid(row=1, column=1,padx=(20,20), pady=(8,8), sticky="w")

    def salva():
        nome = entry_nome.get().strip().capitalize()
        descrizione = entry_descrizione.get().strip().capitalize()
        if nome and descrizione:
            aggiungi_fasi_db(nome, descrizione, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 2, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_progetti_db(descrizione, pm, frame_principale):
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO Progetti (descrizione, projectManager)
    VALUES ( ?, ?)
    ''', (descrizione, pm))
    conn.commit()
    cod_id = cursor.lastrowid   
    messagebox.showinfo("Salvataggio", f"{descrizione} aggiunto con successo!\nID: {cod_id}")
    conn.close()
    visualizza(frame_principale)
    op= "Aggiunta progetto"
    scrittura_file(op)

def aggiungi_progetti(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Progetto", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    label_descrizione= tk.Label(frame_aggiungi, text = "Descrizione", bg = "grey80", font = ("Courier New", 11))
    label_descrizione.grid(row = 0, column=0, padx=(20,20), pady=(20,8), sticky="w")
    entry_descrizione = tk.Entry(frame_aggiungi, width = 70, font = ("Courier New", 11))
    entry_descrizione.grid(row=0, column=1,padx=(20,20), pady=(8,8), sticky="w")
    label_descrizione = tk.Label(frame_aggiungi, text = "Project Manager", bg = "grey80", font = ("Courier New", 11))
    label_descrizione.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    #matr = recupera_matr_dip()
    matr = recupera_matr_dip_pm()
    combo_matr = ttk.Combobox(frame_aggiungi, values= sorted(matr), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 1, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_matr.set("Inserisci matricola")

    def salva():
        descrizione = entry_descrizione.get().strip().capitalize()
        pm = combo_matr.get().strip()
        if descrizione and pm:
            aggiungi_progetti_db(descrizione, pm, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 2, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_attivita_db(nome, descrizione, fase, coordinatore, frame_principale):
    conn = sqlite3.connect('MelottyCompany.db')
    cursor = conn.cursor()
    cursor.execute('''
    INSERT INTO Attivita (nome, descrizione, fase, coordinatore)
    VALUES ( ?, ?, ?, ?)
    ''', (nome, descrizione, fase, coordinatore))
    conn.commit()
    id = cursor.lastrowid   
    messagebox.showinfo("Salvataggio", f"{nome} aggiunto con successo!\nID: {id}")
    conn.close()
    visualizza(frame_principale)
    op= "Aggiunta attività"
    scrittura_file(op)

def aggiungi_attivita(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Attività", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    label_nome= tk.Label(frame_aggiungi, text = "Nome", bg = "grey80", font = ("Courier New", 11))
    label_nome.grid(row = 0, column=0, padx=(20,20), pady=(20,8), sticky="w")
    entry_nome = tk.Entry(frame_aggiungi, width = 30, font = ("Courier New", 11))
    entry_nome.grid(row=0, column=1,padx=(20,20), pady=(8,8), sticky="w")
    label_descr= tk.Label(frame_aggiungi, text = "Descrizione", bg = "grey80", font = ("Courier New", 11))
    label_descr.grid(row = 1, column=0, padx=(20,20), pady=(20,8), sticky="w")
    entry_descr = tk.Entry(frame_aggiungi, width = 50, font = ("Courier New", 11))
    entry_descr.grid(row=1, column=1,padx=(20,20), pady=(8,8), sticky="w")

    ids = recupera_id_fasi()
    label_fasi = tk.Label(frame_aggiungi, text = "Fase", bg = "grey80", font = ("Courier New", 11))
    label_fasi.grid(row = 2, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_ids = ttk.Combobox(frame_aggiungi, values= sorted(ids), width=33, font=("Courier New", 12))
    combo_ids.grid(row = 2, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_ids.set("Inserisci ID")
    matricole = recupera_matr_dip()
    label_matr = tk.Label(frame_aggiungi, text = "Coordinatore", bg = "grey80", font = ("Courier New", 11))
    label_matr.grid(row = 3, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_matr = ttk.Combobox(frame_aggiungi, values= sorted(matricole), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 3, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_matr.set("Inserisci ID")

    def salva():
        nome = entry_nome.get().strip().capitalize()
        descrizione = entry_descr.get().strip().capitalize()
        fase = combo_ids.get().strip()
        coordinatore = combo_matr.get().strip()
        if nome and descrizione and fase and coordinatore:
            aggiungi_attivita_db(nome, descrizione,fase,coordinatore, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 4, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_consultare_db(matricola, id_att, frame_principale):
    try:
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO Consultare (matricolaDipendente, idAttivita)
        VALUES ( ?, ?)
        ''', (matricola, id_att))
        conn.commit()  
        messagebox.showinfo("Salvataggio", f"Consultazione aggiunta con successo!")
        op= "Aggiunta consultazione"
        scrittura_file(op)
    except sqlite3.IntegrityError:
        messagebox.showwarning("Attenzione", "Consultazione già presente!")
    finally:
        conn.close()
        visualizza(frame_principale)
        
def aggiungi_consultare(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Consultazione", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    matricole = recupera_matr_dip()
    label_matr = tk.Label(frame_aggiungi, text = "Dipendente consultato", bg = "grey80", font = ("Courier New", 11))
    label_matr.grid(row = 0, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_matr = ttk.Combobox(frame_aggiungi, values= sorted(matricole), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 0, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_matr.set("Inserisci matricola dipendente")
    ids = recupera_id_attivita()
    label_fasi = tk.Label(frame_aggiungi, text = "Attività", bg = "grey80", font = ("Courier New", 11))
    label_fasi.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_ids = ttk.Combobox(frame_aggiungi, values= sorted(ids), width=33, font=("Courier New", 12))
    combo_ids.grid(row = 1, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_ids.set("Inserisci ID")
    
    def salva():
        matricola = combo_matr.get().strip()
        id_att = combo_ids.get().strip()
        if matricola and id_att:
            aggiungi_consultare_db(matricola, id_att, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 4, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_informare_db(matricola, id_att, frame_principale):
    try:
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO Informare (matricolaDipendente, idAttivita)
        VALUES ( ?, ?)
        ''', (matricola, id_att))
        conn.commit()  
        messagebox.showinfo("Salvataggio", f"Informativa aggiunta con successo!")
        op= "Aggiunta informativa"
        scrittura_file(op)
    except sqlite3.IntegrityError:
        messagebox.showwarning("Attenzione", "Informativa già presente!")
    finally:
        conn.close()
        visualizza(frame_principale)

def aggiungi_informare(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Informativa", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    matricole = recupera_matr_dip()
    label_matr = tk.Label(frame_aggiungi, text = "Dipendente informato", bg = "grey80", font = ("Courier New", 11))
    label_matr.grid(row = 0, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_matr = ttk.Combobox(frame_aggiungi, values= sorted(matricole), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 0, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_matr.set("Inserisci matricola dipendente")
    ids = recupera_id_attivita()
    label_fasi = tk.Label(frame_aggiungi, text = "Attività", bg = "grey80", font = ("Courier New", 11))
    label_fasi.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_ids = ttk.Combobox(frame_aggiungi, values= sorted(ids), width=33, font=("Courier New", 12))
    combo_ids.grid(row = 1, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_ids.set("Inserisci ID")
    
    def salva():
        matricola = combo_matr.get().strip()
        id_att = combo_ids.get().strip()
        if matricola and id_att:
            aggiungi_informare_db(matricola, id_att, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 4, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_operare_db(matricola, id_att, frame_principale):
    try:
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO Operare (matricolaDipendente, idAttivita)
        VALUES ( ?, ?)
        ''', (matricola, id_att))
        conn.commit()  
        messagebox.showinfo("Salvataggio", f"Informativa aggiunta con successo!")
        op= "Aggiunta operatività"
        scrittura_file(op)
    except sqlite3.IntegrityError:
        messagebox.showwarning("Attenzione", "Informativa già presente!")
    finally:
        conn.close()
        visualizza(frame_principale)

def aggiungi_operare(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Operatività", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    matricole = recupera_matr_dip()
    label_matr = tk.Label(frame_aggiungi, text = "Dipendente coinvolto operativamente", bg = "grey80", font = ("Courier New", 11))
    label_matr.grid(row = 0, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_matr = ttk.Combobox(frame_aggiungi, values= sorted(matricole), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 0, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_matr.set("Inserisci matricola dipendente")
    ids = recupera_id_attivita()
    label_fasi = tk.Label(frame_aggiungi, text = "Attività", bg = "grey80", font = ("Courier New", 11))
    label_fasi.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_ids = ttk.Combobox(frame_aggiungi, values= sorted(ids), width=33, font=("Courier New", 12))
    combo_ids.grid(row = 1, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_ids.set("Inserisci ID")
    
    def salva():
        matricola = combo_matr.get().strip()
        id_att = combo_ids.get().strip()
        if matricola and id_att:
            aggiungi_operare_db(matricola, id_att, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 4, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_lavorare_db(matricola, id_pro, frame_principale):
    try:
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO Lavorare (matricolaDipendente, idProgetto)
        VALUES ( ?, ?)
        ''', (matricola, id_pro))
        conn.commit()  
        messagebox.showinfo("Salvataggio", f"Lavoro aggiunta con successo!")
        op= "Aggiunta Lavoro"
        scrittura_file(op)
    except sqlite3.IntegrityError:
        messagebox.showwarning("Attenzione", "Lavoro già presente!")
    finally:
        conn.close()
        visualizza(frame_principale)

def aggiungi_lavorare(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Lavoro", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    matricole = recupera_matr_dip()
    label_matr = tk.Label(frame_aggiungi, text = "Dipendente coinvolto operativamente", bg = "grey80", font = ("Courier New", 11))
    label_matr.grid(row = 0, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_matr = ttk.Combobox(frame_aggiungi, values= sorted(matricole), width=33, font=("Courier New", 12))
    combo_matr.grid(row = 0, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_matr.set("Inserisci matricola dipendente")
    ids = recupera_id_progetti()
    label_progetti = tk.Label(frame_aggiungi, text = "Progetto", bg = "grey80", font = ("Courier New", 11))
    label_progetti.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_progetti = ttk.Combobox(frame_aggiungi, values= sorted(ids), width=33, font=("Courier New", 12))
    combo_progetti.grid(row = 1, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_progetti.set("Inserisci ID")
    
    def salva():
        matricola = combo_matr.get().strip()
        id_pro = combo_progetti.get().strip()
        if matricola and id_pro:
            aggiungi_lavorare_db(matricola, id_pro, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 4, column=0, columnspan=2, padx = 10, pady=20)

def aggiungi_svolgere_db(id_pro, id_fase, frame_principale):
    try:
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('''
        INSERT INTO Svolgere (idProgetto, idFase)
        VALUES ( ?, ?)
        ''', (id_pro, id_fase))
        conn.commit()  
        messagebox.showinfo("Salvataggio", f"Svolgimento aggiunto con successo!")
        op= "Aggiunta Svolgimento"
        scrittura_file(op)
    except sqlite3.IntegrityError:
        messagebox.showwarning("Attenzione", "Svolgimento già presente!")
    finally:
        conn.close()
        visualizza(frame_principale)

def aggiungi_svolgere(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()
    frame_aggiungi = tk.LabelFrame(frame_principale, text="Aggiungi Svolgimento", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    ids = recupera_id_progetti()
    label_progetti = tk.Label(frame_aggiungi, text = "Progetto", bg = "grey80", font = ("Courier New", 11))
    label_progetti.grid(row = 0, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_progetti = ttk.Combobox(frame_aggiungi, values= sorted(ids), width=33, font=("Courier New", 12))
    combo_progetti.grid(row = 0, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_progetti.set("Inserisci ID")
    ids_f = recupera_id_fasi()
    label_fase = tk.Label(frame_aggiungi, text = "Fase", bg = "grey80", font = ("Courier New", 11))
    label_fase.grid(row = 1, column=0,padx=(20,20), pady=(8,8),sticky="w")
    combo_fase = ttk.Combobox(frame_aggiungi, values= sorted(ids_f), width=33, font=("Courier New", 12))
    combo_fase.grid(row = 1, column=1, padx=(20,20), pady=(8,8), sticky="w")
    combo_fase.set("Inserisci ID")
    
    def salva():
        id_pro = combo_progetti.get().strip()
        id_fase = combo_fase.get().strip()
        if id_pro and id_fase:
            aggiungi_svolgere_db(id_pro, id_fase, frame_principale)
        else:
            messagebox.showwarning("Errore", "Tutti i campi devono essere compilati!")

    btm_conferma = tk.Button(frame_aggiungi,  text = "Conferma", command = salva, width = 15, padx=1, pady=1, relief = "groove", bg = "lightcyan4", font = ("Helvetica", 12, "bold"), fg = "white")
    btm_conferma.grid(row = 2, column=0, columnspan=2, padx = 10, pady=20)

def ric_dip_x_titolo(frame_principale):
    for widget in frame_principale.winfo_children():
        widget.destroy()

    def mostra_dipendente(_):
        titolo_dip = combo_titolo.get().strip()
        conn = sqlite3.connect('MelottyCompany.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Dipendenti WHERE titolo = ?', (titolo_dip,))
        dati_dip = cursor.fetchall()
        print(dati_dip)
        conn.close()
        for a in dati_dip:
            print(a, type(a))
        for widget in frame_tree.winfo_children():
            widget.destroy()
        tree = crea_treview_dipendenti(frame_tree, dati_dip)
        tree.pack()

    frame_aggiungi = tk.LabelFrame(frame_principale, text="Ricerca dipendente per titolo", font = ("Courier New", 12, "bold"), padx=10, pady=10, bg = "grey80", width = 500, height = 200, relief="solid")
    frame_aggiungi.pack()
    frame_tree = tk.Label(frame_principale, padx=30, pady=30, bg = "grey80")
    frame_tree.pack(padx = 20, pady = 35)
    label_titolo = tk.Label(frame_aggiungi, text = "Seleziona Titolo", bg = "grey80", font = ("Courier New", 11))
    label_titolo.grid(row = 0, column=0,padx=(20,20), pady=(8,8),sticky="w")
    titoli = recupera_titolo_dip()
    combo_titolo = ttk.Combobox(frame_aggiungi, values= titoli, width=33, font=("Courier New", 12))
    combo_titolo.grid(row = 1, column=0, padx = 10, pady = 10, sticky="w")
    #combo_titolo.set("Inserisci titolo")
    combo_titolo.bind("<<ComboboxSelected>>", mostra_dipendente)

def esci(root):
    root.quit()

def finestra_principale():
    root = tk.Tk()
    root.geometry("1100x530")
    root.minsize(800,530)
    root.title("Melotti Company")
    root.configure(bg = "grey80")

    #frame principale che conterrà "tutto"
    frame_principale = tk.Frame(root, padx=30, pady=30, bg = "grey80")
    frame_principale.pack(fill="both", expand=True)

    menubar = tk.Menu(root)
    menu_home = tk.Menu(menubar, tearoff=0)
    menu_gestione = tk.Menu(menubar, tearoff=0)
    # Sottomenu Aggiungi
    submenu_aggiungi = tk.Menu(menu_gestione, tearoff=0)
    submenu_aggiungi.add_command(label="Dipendente", command= lambda: aggiungi_dipendente(frame_principale))
    submenu_aggiungi.add_command(label="Progetto", command= lambda: aggiungi_progetti(frame_principale))
    submenu_aggiungi.add_command(label="Fase", command= lambda:aggiungi_fasi(frame_principale))
    submenu_aggiungi.add_command(label="Attività", command= lambda: aggiungi_attivita(frame_principale))
    # Sottomenu modifica
    submenu_modifica = tk.Menu(menu_gestione, tearoff=0)
    submenu_modifica.add_command(label="Dipendente")
    submenu_modifica.add_command(label="Progetto")
    submenu_modifica.add_command(label="Fase")
    submenu_modifica.add_command(label="Attività")
    #sottomenu Rimuovi
    submenu_rimuovi = tk.Menu(menu_gestione, tearoff=0)
    submenu_rimuovi.add_command(label="Dipendente", command= lambda: rimuovi_dipendente(frame_principale))
    submenu_rimuovi.add_command(label="Progetto")
    submenu_rimuovi.add_command(label="Fase")
    submenu_rimuovi.add_command(label="Attività")

    #sottomenu Coinvolgimento per aggiungi
    submenu_coinvolgimento_aggiungi = tk.Menu(submenu_aggiungi, tearoff=0)
    submenu_coinvolgimento_aggiungi.add_command(label="Consultazione", command=lambda: aggiungi_consultare(frame_principale))
    submenu_coinvolgimento_aggiungi.add_command(label="Informativa", command=lambda: aggiungi_informare(frame_principale))
    submenu_coinvolgimento_aggiungi.add_command(label="Operatività", command=lambda: aggiungi_operare(frame_principale))
    submenu_coinvolgimento_aggiungi.add_command(label="Lavoro", command=lambda: aggiungi_lavorare(frame_principale))
    submenu_coinvolgimento_aggiungi.add_command(label="Svolgimento", command=lambda: aggiungi_svolgere(frame_principale))
    #sottomenu Coinvolgimento per modifica
    submenu_coinvolgimento_modifica = tk.Menu(submenu_modifica, tearoff=0)
    submenu_coinvolgimento_modifica.add_command(label="Consultazione")
    submenu_coinvolgimento_modifica.add_command(label="Informativa")
    submenu_coinvolgimento_modifica.add_command(label="Operatività")
    submenu_coinvolgimento_modifica.add_command(label="Lavoro")
    submenu_coinvolgimento_modifica.add_command(label="Svolgimento")
    #sottomenu Coinvolgimento per rimuovi
    submenu_coinvolgimento_rimuovi = tk.Menu(submenu_rimuovi, tearoff=0)
    submenu_coinvolgimento_rimuovi.add_command(label="Consultazione")
    submenu_coinvolgimento_rimuovi.add_command(label="Informativa")
    submenu_coinvolgimento_rimuovi.add_command(label="Operatività")
    submenu_coinvolgimento_rimuovi.add_command(label="Lavoro")
    submenu_coinvolgimento_rimuovi.add_command(label="Svolgimento")

    #aggiungo i menu al menu gestione
    menu_gestione.add_cascade(label="Aggiungi", menu=submenu_aggiungi)
    menu_gestione.add_cascade(label="Modifica", menu=submenu_modifica)
    menu_gestione.add_cascade(label="Rimuovi", menu=submenu_rimuovi)
    submenu_aggiungi.add_cascade(label="Coinvolgimento", menu=submenu_coinvolgimento_aggiungi)
    submenu_rimuovi.add_cascade(label="Coinvolgimento", menu=submenu_coinvolgimento_rimuovi)
    submenu_modifica.add_cascade(label="Coinvolgimento", menu=submenu_coinvolgimento_modifica)

    menu_gestione.add_separator()
    menu_gestione.add_command(label="Ricerca", command= lambda: ric_dip_x_titolo(frame_principale))

    menu_home.add_command(label = "Visualizza", command = lambda: visualizza(frame_principale))

    #aggiungo menu alla barra dei menu
    menubar.add_cascade(label="Gestione", menu=menu_gestione)
    menubar.insert_cascade(0, label="Home", menu=menu_home)

    root.config(menu=menubar)
    menu_home.add_separator()
    menu_home.add_command(label="Esci", command= lambda: esci(root))

    visualizza(frame_principale)
    root.mainloop()

crea_db()
apertura_file_testo()
finestra_principale()

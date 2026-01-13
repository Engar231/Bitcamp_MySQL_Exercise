import sqlite3

# Connessione (usa un file oppure ':memory:' per farlo in RAM)
conn = sqlite3.connect("pizzeriaTestJoin.db")
c = conn.cursor()

# Attiva i vincoli di chiave esterna
c.execute("PRAGMA foreign_keys = ON")

# Elimina tabelle esistenti (per test pulito)
c.execute("DROP TABLE IF EXISTS Ordini")
c.execute("DROP TABLE IF EXISTS Clienti")

# Crea le tabelle
c.execute('''
    CREATE TABLE Clienti (
        id INTEGER PRIMARY KEY,
        nome TEXT NOT NULL
    )
''')

c.execute('''
    CREATE TABLE Ordini (
        id INTEGER PRIMARY KEY,
        cliente_id INTEGER,
        pizza TEXT NOT NULL,
        data TEXT NOT NULL,
        FOREIGN KEY (cliente_id) REFERENCES Clienti(id)
    )
''')

# Inserisci dati
clienti = [
    (1, 'Giovanni'),
    (2, 'Elisa'),
    (3, 'Marta')
]
ordini = [
    (1, 1, 'Margherita', '2025-05-01'),
    (2, 2, 'Diavola', '2025-05-02'),
    (3, 1, 'Quattro Stagioni', '2025-05-03'),
    (4, None, 'Marinara', '2025-05-04')
]

c.executemany("INSERT INTO Clienti (id, nome) VALUES (?, ?)", clienti)
c.executemany("INSERT INTO Ordini (id, cliente_id, pizza, data) VALUES (?, ?, ?, ?)", ordini)

conn.commit()

# ESEMPIO 1: INNER JOIN (solo ordini con cliente)
print("\n--- INNER JOIN: Clienti con ordini ---")
c.execute('''
    SELECT C.nome, O.pizza
    FROM Ordini O
    INNER JOIN Clienti C ON O.cliente_id = C.id
''')
for row in c.fetchall():
    print(row)

# ESEMPIO 2: LEFT JOIN (anche ordini anonimi)
print("\n--- LEFT JOIN: Tutti gli ordini (inclusi anonimi) ---")
c.execute('''
    SELECT C.nome, O.pizza
    FROM Ordini O
    LEFT JOIN Clienti C ON O.cliente_id = C.id
''')
for row in c.fetchall():
    print(row)

# ESEMPIO 3: RIGHT JOIN (Left + Left) 
#FROM diventa Clienti anziché ordini e la Left join diventa inversa
print("\n--- RIGHT JOIN: Tutti i clienti, anche quelli che non hanno fatto ordini ---")
c.execute('''
    SELECT C.nome, O.pizza
    FROM Clienti C
    LEFT JOIN Ordini O ON C.id = O.cliente_id
''')
for row in c.fetchall():
    print(row)

# ESEMPIO 4: INNER JOIN (Mostra tutto) - Left + Right (Left + Left)
print("\n--- INNER JOIN: Mostra tutto ---")
c.execute('''
    SELECT C.nome, O.pizza
    FROM Ordini O
    LEFT JOIN Clienti C ON O.cliente_id = C.id
    UNION
    SELECT C.nome, O.pizza
    FROM Clienti C
    LEFT JOIN Ordini O ON C.id = O.cliente_id         
''')
for row in c.fetchall():
    print(row)

# ESEMPIO 5: Conteggio ordini per cliente
print("\n--- COUNT: Numero ordini per cliente ---")
c.execute('''
    SELECT C.nome, COUNT(O.id) as numero_ordini
    FROM Clienti C
    LEFT JOIN Ordini O ON O.cliente_id = C.id
    GROUP BY C.id
''')
for row in c.fetchall():
    print(row)

# BONUS: Clienti senza ordini
print("\n--- Clienti senza ordini ---")
c.execute('''
    SELECT C.nome
    FROM Clienti C
    LEFT JOIN Ordini O ON O.cliente_id = C.id
    WHERE O.id IS NULL
''')
for row in c.fetchall():
    print(row)

conn.close()

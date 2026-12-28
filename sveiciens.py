import sqlite3

vards = input("Kā tevi sauc? : ")
gadi = int(input("Cik tev gadu?: "))
print (f"sveiks, {vards}! Pec 5 gadiem tev bus {gadi + 5} gadi.")

savienojums= sqlite3.connect("lietotaji.db")
kursors= savienojums.cursor()

kursors.execute("""
    CREATE TABLE IF NOT EXISTS cilveki(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vards TEXT NOT NULL,
        vecums INTEGER NOT NULL)
""")
kursors.execute(
    "INSERT INTO cilveki (vards, vecums) VALUES (?, ?)",
    (vards, gadi)
)
savienojums.commit()
savienojums.close()

print("Dati ir saglabāti datu bāzē 'lietotaji.db'")

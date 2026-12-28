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
kursors.execute("SELECT id, vards, vecums FROM cilveki")
visi_cilveki=kursors.fetchall()

print("\n--- Visi saglabātie lietotāji---")
for rinda in visi_cilveki:
    print(f"ID: {rinda[0]} | Vārds: {rinda[1]} | Vecums: {rinda[2]}")

kursors.execute("SELECT id, vards, vecums FROM cilveki WHERE vecums >=18")
pingadigie= kursors.fetchall()

print ("\n--- Pilngadīgie (18+) ---")
for rinda in pingadigie:
    print(f"ID: {rinda[0]} | Vārds: {rinda[1]} | Vecums: {rinda[2]}")

savienojums.close()

print("Dati ir saglabāti datu bāzē 'lietotaji.db'")


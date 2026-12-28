import sqlite3
def izveidot_tabulu(kursors):
    kursors.execute("""
        CREATE TABLE IF NOT EXISTS cilveki(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vards TEXT NOT NULL,
            vecums INTEGER NOT NULL
        )
    """)

def saglabat_cilveku(kursors,vards, gadi):
    kursors.execute(
        "INSERT INTO cilveki (vards, vecums) VALUES (?, ?)",
        (vards, gadi)
    )                    
def paradit_visus(kursors):
    kursors.execute("SELECT id, vards, vecums FROM cilveki")
    visi_cilveki=kursors.fetchall()
    print("\n--- Visi saglabātie lietotāji---")
    for rinda in visi_cilveki:
        print(f"ID: {rinda[0]} | Vārds: {rinda[1]} | Vecums: {rinda[2]}")
def paradit_pilngadigos(kursors):
    kursors.execute("SELECT id, vards, vecums FROM cilveki WHERE vecums >=18")
    pingadigie= kursors.fetchall()
    print ("\n--- Pilngadīgie (18+) ---")
    for rinda in pingadigie:
        print(f"ID: {rinda[0]} | Vārds: {rinda[1]} | Vecums: {rinda[2]}")

def main():
    vards= input("Kā tevi sauc? : ")
    gadi = int(input("Cik tev gadu?: "))
    print (f"sveiks, {vards}! Pec 5 gadiem tev bus {gadi + 5} gadi.")

    savienojums= sqlite3.connect("lietotaji.db")
    kursors =savienojums.cursor()

    izveidot_tabulu(kursors)
    saglabat_cilveku(kursors, vards , gadi)
    savienojums.commit()

    paradit_visus(kursors)
    paradit_pilngadigos(kursors)

    savienojums.close()

    print("Dati ir saglabāti datu bāzē 'lietotaji.db'")
main()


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
def meklet_pec_varda(kursors, meklejamias_vards):
    kursors.execute("SELECT id, vards, vecums FROM cilveki WHERE vards = ?",
        (meklejamias_vards,)
        )
    atrastie= kursors.fetchall()
    print(f"\n--- Meklēšana pēc vārda '{meklejamias_vards}' ---")
    if not atrastie:
        print("Nav atrasts neviens lietotājs ar šo vārdu.")
    else:
        for rinda in atrastie:
            print(f"ID: {rinda[0]} | Vārds: {rinda[1]} | Vecums: {rinda[2]}")
def dzest_pec_id(kursors, ieraksta_id):
    kursors.execute("DELETE FROM cilveki WHERE id = ?", (ieraksta_id,))
    if kursors.rowcount>0:
        print(f"\niearkats ar ID {ieraksta_id} ir dzēsts.")
    else:
        print(f"\niearkats ar ID {ieraksta_id} netika atrasts.")
def atjaunot_vecumu(kursors, ieraksta_id, jaunais_vecums):
    kursors.execute("UPDATE cilveki SET vecums = ? WHERE id = ?", (jaunais_vecums, ieraksta_id))
    if kursors.rowcount > 0:
        print(f"\nIeraksts ar ID {ieraksta_id} ir atjaunināts uz jaunu vecumu: {jaunais_vecums}.")
    else:
        print(f"\nIeraksts ar ID {ieraksta_id} netika atrasts.")
def izveidot_pirkumu_tabulu(kursors):
    kursors.execute("""
        CREATE TABLE IF NOT EXISTS pirkumi(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cilveka_id INTEGER NOT NULL,
            prece TEXT NOT NULL,
            summa REAL NOT NULL,
            FOREIGN KEY (cilveka_id) REFERENCES cilveki(id) on DELETE CASCADE
        )
    """)
def pievienot_pirkumu(kursors, cilveka_id, prece, summa):
    kursors.execute(
        "INSERT INTO pirkumi (cilveka_id, prece, summa) VALUES (?, ?, ?)",
        (cilveka_id, prece, summa)
    )
def paradit_pirkumu_kopsavilkumu(kursors):
    kursors.execute("""
        SELECT 
            c.id,
            c.vards,
            COUNT(p.id) AS pirkumu_skaits,
            COALESCE(SUM(p.summa), 0) AS kopēja_summa
        FROM cilveki c
        LEFT JOIN pirkumi p ON c.id = p.cilveka_id
        GROUP BY c.id, c.vards
        ORDER BY kopēja_summa DESC
    """)
    kopsavilkums = kursors.fetchall()
    print("\n--- Pirkumu kopsavilkums (Join + GROUP BY) ---")
    for rinda in kopsavilkums:
        print(
            f"ID: {rinda[0]} | Vārds: {rinda[1]} | "
            f"Pirkumi: {rinda[2]} | Kopā: {rinda[3]:.2f} EUR")
def main():
    vards= input("Kā tevi sauc? : ")
    gadi = int(input("Cik tev gadu?: "))
    print (f"sveiks, {vards}! Pec 5 gadiem tev bus {gadi + 5} gadi.")

    savienojums= sqlite3.connect("lietotaji.db")
    savienojums.execute("PRAGMA foreign_keys = ON")
    kursors =savienojums.cursor()

    izveidot_tabulu(kursors)
    izveidot_pirkumu_tabulu(kursors)

    saglabat_cilveku(kursors, vards , gadi)
    savienojums.commit()

    jaunais_id = kursors.lastrowid
    pievienot_pirkumu(kursors, jaunais_id, "televizors", 1200.50)
    pievienot_pirkumu(kursors, jaunais_id, "grāmata", 8.00)
    savienojums.commit()


    atjaunot_vecumu(kursors, 2, 30)
    savienojums.commit()

    paradit_visus(kursors)
    paradit_pilngadigos(kursors)
    paradit_pirkumu_kopsavilkumu(kursors)

    meklet = input("\nIevadi vārdu, kuru vēlies meklēt: ")
    meklet_pec_varda(kursors, meklet)

    dzest = input("\nIevadi IDDD, ko dzēst ( vai spied Enter, lai izlaistu): ")
    if dzest:
        dzest_pec_id(kursors, int(dzest))
        savienojums.commit()
        paradit_visus(kursors)
    savienojums.close()

    print("Dati ir saglabāti datu bāzē 'lietotaji.db'")
main()


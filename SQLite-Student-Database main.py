import sqlite3
con = sqlite3.connect("tutorial.db")
cur = con.cursor()
cur.execute("CREATE TABLE Sycs(Name, RollNo, marks)")
res = cur.execute("SELECT * FROM Sycs")
cur.execute("""
    INSERT INTO Sycs VALUES
        ('Vikash', 19, 80),
        ('Anurag', 71, 70)
""")
con.commit()
res = cur.execute("SELECT * FROM Sycs")
rows = res.fetchall()
print(rows)
con.close()

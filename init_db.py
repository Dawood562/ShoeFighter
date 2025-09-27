import sqlite3

con = sqlite3.connect("shoes.db")
cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS Sprites(ShoeName, URL, noIdle INT, noKick INT, noPunch INT, noBlock INT, noUlt INT);")
cur.execute("INSERT INTO Sprites VALUES ('FlipFlop', 'https://media.discordapp.net/attachments/655109016095293451/1068181613642518649/DOY.jpg', '20', '20', '20', '20', '20');")
con.commit()

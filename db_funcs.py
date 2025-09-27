import sqlite3

con = sqlite3.connect("shoes.db")
cursor = con.cursor()


def getImage(cname):
    url = cursor.execute("SELECT URL FROM Sprites WHERE ShoeName=?;", (cname,))
    return url.fetchone()[0]

def getColNums(cname):
    cols = cursor.execute("SELECT noIdle, noKick, noPunch, noBlock, noUlt FROM Sprites WHERE ShoeName=?;", (cname,))
    return cols.fetchone()

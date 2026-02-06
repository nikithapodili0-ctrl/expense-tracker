import sqlite3

db = sqlite3.connect("expense.db")
cur = db.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS exp(
    name TEXT,
    amount INT
)""")

def add():
    n = input("Item: ")
    a = int(input("Amount: "))

    cur.execute("INSERT INTO exp VALUES (?,?)",(n,a))
    db.commit()
    print("Added")

def view():
    print("---- Expenses ----")
    for i in cur.execute("SELECT * FROM exp"):
        print(i)

print("1.Add  2.View")
c = input()

if c=="1":
    add()
else:
    view()

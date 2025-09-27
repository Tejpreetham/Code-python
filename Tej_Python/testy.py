import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Tej.2013.10.7"
)
print(mydb)
c = mydb.cursor()
c.execute("SELECT * FROM customerDB.customer")
f = c.fetchall()
for x in f:
    print(x)
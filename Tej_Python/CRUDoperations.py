import mysql.connector
mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="Tej.2013.10.7",
  database = ("customerDB")
)
c = mydb.cursor()
flat = 1
y = input("Enter a letter from CRUDI(C = CREATE TABLE,R = READ,U =UPDATE,D = DELETE,I = INSERT) or enter x to stop")
while y != "x" or  y != "X":
  y = input("Enter a letter from CRUDI(C = CREATE TABLE,R = READ,U =UPDATE,D = DELETE,I = INSERT) or enter x to stop")

  if y == "c" or y =="C" :
    c.execute("""CREATE TABLE customerDB.workers5(wID  INT AUTO_INCREMENT PRIMARY KEY,wname  varchar(50))""")
    mydb.commit
  elif y == "I" or y == "i":
    username = input("""Enter a name  """)
    c.execute(f"""INSERT INTO customerDB.workers5 (wname) VALUES ("{username}")""")
    mydb.commit
  elif y == "r" or y ==  "R":
    c.execute("SELECT * FROM customerDB.workers5")
    result = c.fetchall()
    for x in result:
      print(x)

  elif y == "U" or y =="u":
    C =  input("""Enter some changes in values (for example:wname = "Kevin") """)
    CON =  input("""Enter a condition (for example:wname = "Jim") """)
    c.execute(f"""UPDATE customerDB.workers5 SET {C} WHERE {CON}""")
    mydb.commit
  elif y == "D" or y =="d":
    CON2 =  input("""Enter a condition (for example:wname = "Jim") """)
    c.execute(f"""DELETE FROM customerDB.workers5 WHERE {CON2}""")
    mydb.commit
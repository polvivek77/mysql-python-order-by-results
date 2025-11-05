import mysql.connector
mydb = mysql.connector.connect(
    host = "localhost",
    user = "root",
    passwd = "password@123",
    database = "firstdb"
)

mycursor = mydb.cursor()
sql_querry = "select * from residents order by name desc"
mycursor.execute(sql_querry)
myoutput = mycursor.fetchall()

for output in myoutput:
    print(output)

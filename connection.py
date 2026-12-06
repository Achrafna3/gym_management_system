import mysql.connector
mydb = None
#table creation sql

filfil=open("database_prep/generat.sql","r").read()
listfil= filfil.split(";")


sqlfile_str_ = open("database_prep/creation.sql","r").read()
listquiris= sqlfile_str_.split(";")

def con():
    try:
       global mydb 
       mydb = mysql.connector.connect(
         host="localhost",
         user="root",
         password="",
         port="3306",
         autocommit=True)
    except:
      print("not db exist yet run xamp and use port 3306\n ask creator")
      
def fill():
    if mydb is not None:
        cursor=mydb.cursor()
        for i in listquiris:
            if i.strip() != "":
               cursor.execute(i)
def fillgenedata():
    if mydb is not None:
        cursor=mydb.cursor()
        for i in listfil:
            if i.strip() != "":
               cursor.execute(i)
   # mydb.commite()
   
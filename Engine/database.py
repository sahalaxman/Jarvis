import sqlite3          # use for making database our system

connec = sqlite3.connect("jarvis.database")         # create database in jarvis.
cursor = connec.cursor()        # "cursor" is used to execute the query..


query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(200), path VARCHAR(1000))" # we make a table for our database in our syntem command
cursor.execute(query)       # here we execute the query

# query = "DELETE FROM sys_command "
# cursor.execute(query)
# connec.commit()

# query = "INSERT INTO sys_command VALUES (null, 'One note', 'C:\\Program Files\\Microsoft Office\\root\\Office16\\ONENOTE.exe')"         # we insert sytem's name & their url in this table.
# cursor.execute(query)
# connec.commit()


query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(200), url VARCHAR(1000))" # we make a table for our database in our web pages..
cursor.execute(query)

query = "INSERT INTO web_command VALUES (null, 'flipkart', 'https://flipkart.in/')" # we insert sytem's name & their url in this table.
cursor.execute(query)
connec.commit()


# Create database

import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="yourusername",
  password="yourpassword"
)

mycursor = mydb.cursor()

mycursor.execute("CREATE DATABASE mydatabase")




# Check if database exists
import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="yourusername",
  password="yourpassword"
)

mycursor = mydb.cursor()

mycursor.execute("SHOW DATABASES")

for x in mycursor:
  print(x)


# Try connecting to database

import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="yourusername",
  password="yourpassword",
  database="mydatabase"
)




# Build inventory list of all products that I'm interested in buying
# another list for things on sale
#       if item is referencing another, make note of that item, category, etc


# Calculator for "2 for $2" 
# Example: Almond milk | 96oz = $4.67 | 64oz = 2.37
# the 96 was out of stock, bought the 64oz cartons with the 2 for $2 coupon. Receipt did say I 


oz = 64
ppoz = 0        # price per oz








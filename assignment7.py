import psycopg2

def create_table():
    conn = psycopg2.connect(dbname="postgres", host="localhost", user="postgres", password="admin", port=5432)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS Students(
                   Name text, 
                   Number int, 
                   Cours text, 
                   Location text);''')
    
    print("Table created successfully")
    conn.commit()
    cursor.close()
    conn.close()

def inster_data():
    conn = psycopg2.connect(dbname="postgres", host="localhost", user="postgres", password="admin", port=5432)
    cursor = conn.cursor()
    name = input("Enter Your Name: ")
    number= input("Enter Your Number: ")
    cours = input("Enter Your Cours Name: ")
    location = input("Enter Your Location: ")
    query = ('''insert into Students(name,number,cours, location) values(%s,%s,%s,%s);''')
    cursor.execute(query,(name,number,cours,location))
    print("Data added Successfully")
    conn.commit()
    cursor.close()
    conn.close()

def show_table():
    conn = psycopg2.connect(dbname="postgres", host="localhost", user="postgres", password="admin", port=5432)
    cursor = conn.cursor()
    cursor.execute('''select * from Students;''')
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.commit()
    cursor.close()
    conn.close()

create_table()
inster_data()
show_table()

import sqlite3

def init_db():
    #connect to the database (or create it if it doesn't exist)
    conn = sqlite3.connect("urls.db")
    #create a cursor object to execute SQL commands
    cursor = conn.cursor()

    #create a table to store the original URLs and their corresponding short codes
    cursor.execute("""CREATE TABLE IF NOT EXISTS urls (
                   id INTEGER PRIMARY KEY AUTOINCREMENT, 
                   original_url TEXT NOT NULL, 
                   short_code TEXT NOT NULL)
                   """)
    #commit the changes and close the connection
    conn.commit()
    conn.close()
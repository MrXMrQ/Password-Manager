import sqlite3

sql_statements = [ 
    """
    CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            website TEXT
    )
    """
]

try:
    with sqlite3.connect("password.db") as conn:
        print(f"Opened SQLite database with version {sqlite3.sqlite_version} successfully.")
        
        cursor = conn.cursor()
        
        for statement in sql_statements:
            cursor.execute(statement)
            
        conn.commit()
        
        sql = """
        INSERT INTO passwords(username, password, website)
        VALUES ("bob", "bobpw1234", "http://bobswebsite.com")
        """
        
        cursor.execute(sql)
        
        conn.commit()
        

except sqlite3.OperationalError as e:
    print("Failed to open database:", e)
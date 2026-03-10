import sqlite3
class DB_Manager:
    def __init__(self,db):
        self.db=db
        self.connection=None
    def connect(self):
        self.connection=sqlite3.connect(self.db,check_same_thread=False)
        self.connection.execute(''' create table IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT
        ) 
         ''')
        
        self.connection.commit()
        
    def execute(self,query:str,param:tuple=()):
        cursor=self.connection.cursor()
        cursor.execute(query,param)
        self.connection.commit()
        return cursor.fetchall()
    
    def fetchone(self,query:str,param:tuple=()):
        cursor=self.connection.cursor()
        cursor.execute(query,param)
        self.connection.commit()
        return cursor.fetchone()
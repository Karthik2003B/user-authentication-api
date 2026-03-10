class REPO:
    def __init__(self,db_manager):
        self.db_manager=db_manager
        
    def register(self,name,email,password):
        query="insert into users(name,email,password) values(?,?,?)"
        self.db_manager.execute(query,(name,email,password,))
        
    def get_all(self):
        query="select * from users"
        return self.db_manager.execute(query)
        
    def get_user_by_id(self,user_id):
        query="select * from users where id=?"
        return self.db_manager.fetchone(query,(user_id,))
    
    def get_user_by_email(self,email):
        query="select * from users where email=?"
        return self.db_manager.fetchone(query,(email,))
    
    def delete_user(self,user_id):
        query="delete from users where id=?"
        self.db_manager.execute(query,(user_id,))
        
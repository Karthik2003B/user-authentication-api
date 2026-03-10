from security import hash_password,verify_password,verify_token,create_token
from fastapi import HTTPException
class User_Services:
    def __init__(self, repo, logger):
        self.repo=repo
        self.logger=logger
        
    def register(self,name,email,password):
        user=self.repo.get_user_by_email(email)
        if user:
            raise HTTPException(status_code=400,detail="user already exists")

        hashed=hash_password(password)
        self.logger.info(f"{email} is registered")
        self.repo.register(name,email,hashed)
        return {"message":f"{email} registered successfully"}
    
    def login(self,email,password):
        user=self.repo.get_user_by_email(email)
        if not user:
            raise HTTPException(status_code=404,detail="user not exists")
        if not verify_password(password,user[3]):
            raise HTTPException(status_code=401,detail="Invalid password")
        self.logger.info(f"{email} logged in")
        token=create_token({"user_id":user[0]})
        return {"message":"login successful","token":token}
    
    def get_all_users(self):
        return self.repo.get_all()
    
    def get_user_by_id(self,user_id):
        return self.repo.get_user_by_id(user_id)
    
    def delete_user(self,user_id):
        self.repo.delete_user(user_id)
    
        
    
    
    
            
        
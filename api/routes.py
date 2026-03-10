from fastapi import APIRouter
from fastapi import Depends
from security import verify_token
router=APIRouter()

def routes(services):
    @router.post("/register")
    def register(name:str,email:str,password:str):
        return services.register(name,email,password)
    @router.post("/login")
    def login(email:str,password:str):
        return services.login(email,password)
    @router.get("/users")
    def get_all_users(payload=Depends(verify_token)):
        return services.get_all_users()
    @router.get("/users/{user_id}")
    def get_user_by_id(user_id:int,payload=Depends(verify_token)):
        return services.get_user_by_id(user_id)
    @router.delete("/users/{user_id}")
    def delete_user(user_id:int,payload=Depends(verify_token)):
        return services.delete_user(user_id)
    return router
    
        
        
        
    
    
from passlib.context import CryptContext
from jose import jwt,JWTError
from fastapi import Depends,HTTPException
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials
import datetime

security=HTTPBearer()

pwd_context=CryptContext(schemes=['bcrypt'],deprecated="auto")
SECRET_KEY="supersecretkey"
ALGORITHM="HS256"

def hash_password(password:str):
    return pwd_context.hash(password)

def verify_password(password:str,hashed:str):
    return pwd_context.verify(password,hashed)

def create_token(data:dict):
    payload=data.copy()
    payload['exp']=datetime.datetime.now()+datetime.timedelta(hours=1)
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)

def verify_token(credentials:HTTPAuthorizationCredentials=Depends(security)):
    token=credentials.credentials
    
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
       
    except JWTError:
        raise HTTPException(status_code=401,detail="Invalid token")
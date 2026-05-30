from pydantic import BaseModel
from typing import List, Optional

class ProductBase(BaseModel):
    productCode : str
    productName : str
    productLine : str
    buyPrice : float
    quantityInStock : int
    
    class Config:
        from_attributes = True
        
class UserBase(BaseModel):
    username : str

class UserCreate(BaseModel):
    password :str
    
class UserOut(BaseModel):
    id : int
    role : str
    
    class Config:
        from_attributes = True
        
class Token(BaseModel):
    access_token : str
    token_type : str
    
class TokenData(BaseModel):
    username : Optional[str] = None
    
class OrderItemCreate(BaseModel):
    productCode : str
    quantityOrdered : int
    
class OrderCreate(BaseModel):
    customerNumber : int
    items : List[OrderItemCreate]
    
#za reg korisnika
class UserCreate(BaseModel):
    username : str
    password : str
    confirm_password: str
    
#za login
class UserLogin(BaseModel):
    username:str
    password: str
    
class TokenRefreshRequest(BaseModel):
    refresh_token: str
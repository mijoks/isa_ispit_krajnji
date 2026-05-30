from datetime import datetime, timedelta, timezone
import uuid  
from fastapi import HTTPException, Depends, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext

SECRET_KEY = 'bs2iiWP9hhCm0brS'
ALGORITHM = 'HS256'
TOKEN_EXPIRE_MINUTES = 30
REFRESH_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7

pwd_context = CryptContext(schemes=["bcrypt"], deprecated='auto')
oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')

def get_password_hash(password: str):
    return pwd_context.hash(password)

def verify_password(plain_pass: str, hashed_pass: str):
    return pwd_context.verify(plain_pass, hashed_pass)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    
    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=TOKEN_EXPIRE_MINUTES)

    to_encode.update({
        'exp': expire,
        'iat': now,                           
        'jti': str(uuid.uuid4()),              
        'type': 'access'
    })
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    sada = datetime.now(timezone.utc)
    expire = sada + timedelta(minutes=REFRESH_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({
        "exp": expire, 
        "iat": sada,
        "jti": str(uuid.uuid4()),
        "type": "refresh"
    }) 
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def get_curr_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token nije validan ili je istekao",
        headers={"WWW-Authenticate": "Bearer"}
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get('sub')
        role: str = payload.get('role')
        
        if username is None or role is None:
            raise credentials_exception
        return {'username': username, 'role': role}
    except JWTError:
        raise credentials_exception
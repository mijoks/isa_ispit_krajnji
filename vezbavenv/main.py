from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import session
import models, schemas,auth
from datetime import datetime,timedelta
from jose import JWTError, jwt
from fastapi.middleware.cors import CORSMiddleware
from auth import get_curr_user
from fastapi.security import OAuth2PasswordRequestForm



app = FastAPI()

origins = [
    "http://localhost:4200",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()
        
@app.get('/proizvodi',response_model=list[schemas.ProductBase])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()
    #return db.query(models.Product).filter(models.Product.buyPrice > 50).all()
    
@app.get('/prodizvodi/{id}',response_model=schemas.ProductBase)
def get_product_by_id(id:str,db: Session = Depends(get_db)):
    proizvod = db.query(models.Product).filter(models.Product.productCode == id).first()
    if not proizvod:
        return HTTPException(status_code=404,detail="Proizvod nije pronadjen")
    else:
        return proizvod
    
@app.post('/proizvodi',response_model=schemas.ProductBase)
def create_product(proizvod_in:schemas.ProductBase,db:Session = Depends(get_db),current_user : dict= Depends(get_curr_user)):
    if current_user.get('role') != 'admin':
        raise HTTPException(status_code=403,detail='Nemate prava da pravite nov proizvod')
    
    postojeci = db.query(models.Product).filter(models.Product.productCode == proizvod_in.productCode).first()
    if postojeci:
        raise HTTPException(status_code=400,detail="Proizvod sa tim kodom vec postoji")
    novi_proizvod = models.Product(
        productCode = proizvod_in.productCode,
        productName = proizvod_in.productName,
        buyPrice  = proizvod_in.buyPrice,
        productLine = proizvod_in.productLine,
        quantityInStock = proizvod_in.quantityInStock
    )
    db.add(novi_proizvod)
    db.commit()
    db.refresh(novi_proizvod)
    return novi_proizvod

@app.put('/proizvod/{id}',response_model=schemas.ProductBase)
def update_product(id:str,podaci:schemas.ProductBase,db:Session = Depends(get_db),current_user:dict = Depends(get_curr_user)):
    
    if current_user.get('role') != 'admin':
        raise HTTPException(status_code=403,detail='Nemate prava da azurirate proizvod')
    
    proizvod = db.query(models.Product).filter(schemas.ProductBase.productCode == id).first()
    if not proizvod:
        raise HTTPException(status_code=404,detail="Proizvod nije pronadjen")
    
    proizvod.productName = podaci.productName,
    proizvod.productName = podaci.productName,
    proizvod.productLine = podaci.productLine,
    proizvod.buyPrice = podaci.buyPrice,
    proizvod.quantityInStock = podaci.quantityInStock
    
    db.commit()
    db.refresh(proizvod)
    return proizvod

@app.get('/kupac/{id}/narudzbine')
def get_customer_orders(id:int,db:Session = Depends(get_db)):
    kupac = db.query(models.Customer).filter(models.Customer.customerNumber == id).first()
    return kupac.orders


@app.delete('/proizvodi/{id}')
def delete_product(id:str,db:Session = Depends(get_db),current_user: dict = Depends(get_curr_user)):
    
    if current_user.get('role') != 'admin':
        raise HTTPException(status_code=403,detail='Nemate prava da brisete proizvod')
    
    proizvod = db.query(models.Product).filter(models.Product.productCode == id).first()
    if not proizvod:
        raise HTTPException(status_code=404,detail="Proizvod sa tim kodom nije pronadjen")
    
    db.delete(proizvod)
    db.commit()
    return f"Proizvod sa ID-jem {id} je obrisan"

@app.post('/napravi-narudzbinu')
def create_order(order_in:schemas.OrderCreate,db : Session = Depends(get_db)):
    
    kupac_id = 103
    
    
    last_id = db.query(func.max(models.Order.orderNumber)).scalar()
    new_id = (last_id or 0) + 1
    
    #kreiranje novog ordera
    nova_narudbina = models.Order(
        orderNumber = new_id,
        orderDate = datetime.now().date(),
        requiredDate = datetime.now().date() + timedelta(days=3),
        status = 'In Process',
        customerNumber = kupac_id
    )
    
    
    db.add(nova_narudbina)
    
    
    
    counter = 1
    
    for item in order_in.items:
        proizvod = db.query(models.Product).filter(models.Product.productCode == item.productCode).first()
        if not proizvod:
            db.rollback()
            raise HTTPException(status_code=404,detail='Proizvod nije pronadjen')
        if proizvod.quantityInStock < item.quantityOrdered:
            db.rollback()
            raise HTTPException(status_code=400,detail='Nema dovoljno proizvoda na lageru')
        
        proizvod.quantityInStock -= item.quantityOrdered
        
        #pravimo novi OrderDetail stavku
        nova_stavka = models.OrderDetail(
            productCode = item.productCode,
            quantityOrdered = item.quantityOrdered,
            priceEach = proizvod.buyPrice,
            orderLineNumber = counter
        )
        
        nova_narudbina.items.append(nova_stavka)
        counter += 1
    try:
        db.commit()
        db.refresh(nova_narudbina)
    except Exception as e:
        db.rollback()
        print(f"Greska {e}")
        raise HTTPException(status_code=400,detail="Sistemska greska")
    return {"message": "Uspesno", "orderNumber": nova_narudbina.orderNumber, "broj_stavki":len(nova_narudbina.items)}


@app.post('/register')
def register(user_in:schemas.UserCreate,db:Session=Depends(get_db)):
    if user_in.password != user_in.confirm_password:
        raise HTTPException(status_code=400, detail="Lozinke se ne poklapaju!")
    
    postojeci_user = db.query(models.User).filter(models.User.username == user_in.username).first()
    if postojeci_user:
        raise HTTPException(status_code=400, detail="Korisnik sa ovim username-om vec postoji")
    
    hash_pass = auth.get_password_hash(user_in.password) #hesujemo password 
    
    novi_korisnik = models.User(
        username = user_in.username,
        hashed_password = hash_pass,
        role = 'user'
    )
    db.add(novi_korisnik)
    db.commit()
    
    return {'message':'Uspesna registracija'}

@app.post('/login')
def login(user_in:OAuth2PasswordRequestForm = Depends(),db:Session = Depends(get_db)):
    korisnik = db.query(models.User).filter(models.User.username == user_in.username).first()
    
    if not korisnik or not auth.verify_password(user_in.password,korisnik.hashed_password):
        raise HTTPException(status_code= 401,detail='Pogresno korisnicko ime ili lozinka')
    
    podaci_za_token ={
        'sub':str(korisnik.userId),
        'username':korisnik.username,
        'role':korisnik.role
    }
    
    access_token = auth.create_access_token(data = podaci_za_token)
    refresh_token = auth.create_refresh_token(data=podaci_za_token)

    return {
        'access_token':access_token,
        'refresh_token': refresh_token,
        'token_type': 'bearer'
    }
    
@app.post('/refresh')
def refresh_token(payload_in:schemas.TokenRefreshRequest,db:Session = Depends(get_db)):
    exception_greska = HTTPException(
        status_code=401, 
        detail="Refresh token nije validan ili je istekao"
    )
    
    try:
        payload = jwt.decode(payload_in.refresh_token,auth.SECRET_KEY,algorithms=[auth.ALGORITHM])
        
        if payload.get('type') != 'refresh':
            raise exception_greska
        
        username : str = payload.get('sub')
        if username is None:
            raise exception_greska
        
        korisnik = db.query(models.User).filter(models.User.username == username).first()
        
        if not korisnik:
            raise exception_greska
        
        novi_podaci = {"sub": korisnik.username, "role": korisnik.role}
        novi_access_token = auth.create_access_token(data=novi_podaci)
        
        return {
            "access_token": novi_access_token,
            "token_type": "bearer"
        }
        
    except JWTError:
        raise exception_greska
from sqlalchemy import Column, Integer, String, Float,Date,ForeignKey
from database import Base
from sqlalchemy.orm import relationship


class Customer(Base):
    __tablename__ = 'customers'
    customerNumber = Column(Integer,primary_key=True,index=True)
    customerName = Column(String(50))
    contactLastName = Column(String(50))
    contactFirstName=Column(String(50))
    phone=Column(String(50))
    city =Column(String(50))
    
    orders = relationship('Order',back_populates='customer')
    
class Order(Base):
    __tablename__ = 'orders'
    orderNumber=Column(Integer,primary_key=True,index=True)
    orderDate = Column(Date)
    requiredDate = Column(Date)
    status = Column(String(15)) 
    customerNumber= Column(Integer,ForeignKey("customers.customerNumber"))
    
    customer = relationship('Customer',back_populates='orders')
    items = relationship('OrderDetail',back_populates='order')
    
class OrderDetail(Base):
    __tablename__ = 'orderdetails'
    orderNumber=Column(Integer,ForeignKey("orders.orderNumber"),primary_key=True,index=True)
    productCode = Column(String(15),ForeignKey("products.productCode"),primary_key=True)
    quantityOrdered = Column(Integer)
    priceEach = Column(Float)
    orderLineNumber = Column(Integer)
    
    order = relationship('Order',back_populates='items')
    product = relationship("Product")
    
class Product(Base):
    __tablename__ = 'products'
    productCode = Column(String(15),primary_key=True,index=True)
    productName = Column(String(70))
    productLine = Column(String(50))
    quantityInStock = Column(Integer)
    buyPrice = Column(Float)
    
    order_details = relationship("OrderDetail", back_populates="product", cascade="all, delete-orphan")
    
class User(Base):
    __tablename__ = "users"
    userId = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    role = Column(String(20), default="user")
    
    customerNumber = Column(Integer, ForeignKey("customers.customerNumber"), nullable=True)
    customer = relationship("Customer")
    
    
 
from fastapi import FastAPI
from model import *

 

app = FastAPI()
list_product=[
    Product(1,"Mouse","Good Mouse",102.36,11),
    Product(2,"Laptop","Good Laptop",115.36,36),
    Product(3,"Keyboard","Good Keyboard",125.36,45),
    Product(4,"Headphone","Good Headphone",130.36,396),
]

list_product_model=[
    Product(id=1,name="Mouse",description="Good Mouse",price=102.36,quantity=11),
    Product(id=2,name="Laptop",description="Good Laptop",price=115.36,quantity=36),
    Product(id=3,name="Keyboard",description="Good Keyboard",price=125.36,quantity=45),
    Product(id=4,name="Headphone",description="Good Headphone",price=130.36,quantity=396),
]

@app.get("/")
def root():
    return "Allah AKbar"

@app.get("/products/old")
def get_product():
    return list_product
@app.get("/products")
def get_product():
    return list_product_model
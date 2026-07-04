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
    ProductModel(id=1,name="Mouse",description="Good Mouse",price=102.36,quantity=11),
    ProductModel(id=2,name="Laptop",description="Good Laptop",price=115.36,quantity=36),
    ProductModel(id=3,name="Keyboard",description="Good Keyboard",price=125.36,quantity=45),
    ProductModel(id=4,name="Headphone",description="Good Headphone",price=130.36,quantity=396),
]

@app.get("/")
def root():
    return {"success":True,"message":"Working"}

@app.get("/products/old")
def get_product():
    return {
        "success":True,
        "products":list_product
    }     
@app.get("/products")
def get_product_new():
    return {
        "success":True,
        "data":list_product
    } 

@app.get("/product/{id}")
def get_single_product(id: int):
    for product in list_product_model:
        if product.id == id :
            return {
        "success":True,
        "data":product
    } 
    return "product not found"    

@app.post("/product/")
def add_product(product: ProductModel):
    list_product_model.append(product)
    return "product added Sucssfully"    

@app.put("/product/{id}")
def single_product_update(id: int, product: ProductModel):
    for index, item in enumerate(list_product_model):
        if item.id == id:
            list_product_model[index] = product
            return "product is updated"

    return "product not found"

@app.delete("/product/{id}")
def delete_product_from_list(id: int):
    for index, item in enumerate(list_product_model):
        if item.id == id:
            del(list_product_model[index])
            return "product deleted"
    return "product not found"      
      
    

class Student:
    # def __init__(self):
    #     pass
    def full_name(self,first_name = '',last_name= ''):
        return (f"The full name is {first_name} {last_name}")
    


student=Student().full_name("Touhidul","Islam")
print(student)

class Product:
    def __init__(self, id, sku, name, price=0.00):
        self.id = id
        self.sku = sku
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Product(id={self.id}, sku='{self.sku}', name='{self.name}', price={self.price})"


products = []

data = [
    {
        "id": 1000,
        "sku": "s1",
        "name": "product1",
        "price": 150.50
    },
    {
        "id": 1001,
        "sku": "s2",
        "name": "product2",
        "price": 250.75
    },
    {
        "id": 1003,
        "name": "product3",
     
    },
    {
        "id": 1001,
        "sku": "s2",
        "name": "product4",
    },
]

data[2]["sku"]='S4'

for single_data in data:
    products.append(
        Product(
            single_data["id"],
            single_data.get("sku",None),
            single_data["name"],
            single_data.get("price",0.00) 
        )
    )

for single_product_object in products:
    if single_product_object.sku is None:
        print(f"The Bad Product {single_product_object}")

    elif single_product_object.price == 0:
        print(f"The Bad Product {single_product_object}")

    else:
        print(f"The Good Product {single_product_object}")  
         

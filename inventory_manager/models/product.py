import datetime


class Product:
    def __init__(self, id='', name='', description='', category_id='', supplier_id='', price='', cost='', quantity='', min_quantity='', sku='', created_ad='', updated_at=''):
        self.id = id
        self.name = name
        self.description = description
        self.category_id = category_id
        self.supplier_id = supplier_id
        self.price = price
        self.cost = cost
        self.quantity = quantity
        self.min_quantity = min_quantity
        self.sku = sku
        self.created_ad = created_at=datetime.datetime.now()
        self.updated_at = updated_at=datetime.datetime.now()
    
    def __str__(self):
        return f"{self.id},{self.name},{self.description},{self.category_id},{self.supplier_id},{self.price},{self.cost},{self.quantity},{self.min_quantity},{self.sku},{self.created_ad},{self.updated_at}"
        
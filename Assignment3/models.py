# ---------- models.py ----------

class Product:
    def __init__(self, name, stock, price, location, tags):
        self.name = name
        self.stock = stock
        self.price = price
        self.location = location
        self.tags = set(tags)

    def value(self):
        return self.stock * self.price

    def describe(self):
        return f"{self.name} | Stock: {self.stock} | Price: ₹{self.price} | Location: {self.location} | Tags: {self.tags}"

class FoodProduct(Product):
    def __init__(self, name, stock, price, location, tags, expiry_date):
        super().__init__(name, stock, price, location, tags)
        self.expiry_date = expiry_date

    def describe(self):
        return super().describe() + f" | Expiry: {self.expiry_date}"

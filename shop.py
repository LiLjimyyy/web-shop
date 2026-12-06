class Product:
    def __init__(self, sku, name, price):
        if not sku:
            raise ValueError("sku is required")
        self.sku = sku
        self.name = name
        self.price = price

def find_by_name(products, text):
    return [p for p in products if text.lower() in p.name.lower()]

def apply_discount(price, percent):
    percent = max(min(percent, 100), 0)  
    return price * (100 - percent) / 10

def add_tax(price, rate=0.15):
    return price * (1 + rate)

def apply_coupon(price):
    return max(price -5 , 0)

def total_value(products):
    return sum(p.price for p in products)

# note
# one
# two
# wip 1
# wip 2
# Agi
# A
# in progress

def search_by_name(products, text):
    return [p for p in products if text.lower() in p.name.lower()]

def format_price(price):
    return f"{price:,} Toman"

def list_names(products):
    return [p.name for p in products]

def count_products(products):
    return len(products)

def low_stock(stock, limit=5):
    return [sku for sku, qty in stock.items() if qty < limit]
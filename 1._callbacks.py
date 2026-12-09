# CALLBACKS - Jumia Sorting Example
# Main idea: Pass a function in, call it later

products = [
    {"name": "Laptop", "price": 1200, "rating": 4.5},
    {"name": "Smartphone", "price": 800, "rating": 4.7},
    {"name": "Headphones", "price": 150, "rating": 4.3}
]

# MAIN: This function takes ANOTHER function as input
# key_function is the callback - it decides HOW to sort
def sort_products(products, key_function):
    return sorted(products, key=key_function)

# CALLBACK 1: Just tells sorted() - "look at the price"
def sort_by_price(product):
    return product["price"]

# CALLBACK 2: Just tells sorted() - "look at the rating"
def sort_by_rating(product):
    return product["rating"]

# MAIN: Same function, different callback = different result
# NOTE: No brackets! sort_by_price, NOT sort_by_price()
# We pass it, we don't call it yet
print(sort_products(products, sort_by_price))
print(sort_products(products, sort_by_rating))
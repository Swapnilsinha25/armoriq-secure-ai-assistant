products = [
    {"name": "Headphones Basic", "price": 1500},
    {"name": "Headphones Pro", "price": 3500},
    {"name": "Phone Basic", "price": 8000},
    {"name": "Phone Pro", "price": 15000},
    {"name": "Laptop Basic", "price": 45000}
]

def reason(user_request):

    request = user_request.lower()

    if "headphone" in request:
        return "headphones"

    elif "phone" in request:
        return "phone"

    elif "laptop" in request:
        return "laptop"

    else:
        return None


def find_product(product_type):

    if not product_type:
        return None

    for product in products:

        if product_type in product["name"].lower():

            return product

    return None
USER_BUDGET = 10000

def check_policy(product):

    if product["price"] <= USER_BUDGET:
        return True

    return False

import random

# Buyer decision
def buyer_decision(buyer, seller):

    if buyer["offer"] < buyer["max_price"]:

        price_change = random.randint(1, 8)

        buyer["offer"] += price_change

        if buyer["offer"] > buyer["max_price"]:
            buyer["offer"] = buyer["max_price"]
        if buyer["offer"] == buyer["max_price"]:
            print("Buyer has reached the maximum price.")

        print("Buyer increases the offer by:", price_change)

        return False

    else:
        print("Buyer cannot increase the offer anymore.")



# Seller decision
def seller_decision(buyer, seller):

    if seller["offer"] > seller["min_price"]:

        price_change = random.randint(1, 8)

        seller["offer"] -= price_change

        if seller["offer"] < seller["min_price"]:
            seller["offer"] = seller["min_price"]
        if seller["offer"] == seller["min_price"]:
            print("Seller has reached the minimum price.")

        print("Seller decreases the offer by:", price_change)

        return False

    else:
        print("Seller cannot decrease the offer anymore.")

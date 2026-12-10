
# Multi-Agent Negotiation Simulator

import random
from negotiation import run_negotiation


# Initialize buyer and seller

buyer_max_price = random.randint(90, 150)
buyer_initial_offer = random.randint(40, 80)

seller_min_price = random.randint(80, 130)
seller_initial_offer = random.randint(seller_min_price, 180)


# Create buyer and seller

buyer = {
    "name": "Buyer",
    "max_price": buyer_max_price,
    "offer": buyer_initial_offer
}

seller = {
    "name": "Seller",
    "min_price": seller_min_price,
    "offer": seller_initial_offer
}


# Display initial information

print("Negotiation Simulator")
print("-------------------------------------")

print("Buyer:", buyer)
print("Seller:", seller)

print("Potential Deal:", buyer["max_price"] >= seller["min_price"])


# Start negotiation

run_negotiation(buyer, seller)

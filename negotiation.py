

from agents import buyer_decision, seller_decision


# Check whether a deal is reached

def check_deal(buyer, seller):

    if buyer["offer"] >= seller["offer"]:
        deal_price = seller["offer"]
        return deal_price

    return False


def run_negotiation(buyer, seller):

    negotiation_history = []
    deal_price = False
    negotiation_status = "ongoing"

    buyer_limit_reached = False
    seller_limit_reached = False

    seller_extra_attempts = 0
    buyer_extra_attempts = 0

    round_number = 1


    while round_number <= 20:

        print("\nRound:", round_number)

        deal_price = check_deal(buyer, seller)

        if deal_price:
            negotiation_status = "success"
            break

        buyer_offer_before = buyer["offer"]
        buyer_decision(buyer, seller)

        if buyer["offer"] == buyer["max_price"]:
            buyer_limit_reached = True

        deal_price = check_deal(buyer, seller)

        if deal_price:
            negotiation_status = "success"

            negotiation_history.append({
                "round": round_number,
                "buyer_offer": buyer["offer"],
                "seller_offer": seller["offer"]
            })
            break

        if seller_limit_reached and buyer["offer"] > buyer_offer_before:
            buyer_extra_attempts += 1
            print("Buyer extra attempts:", buyer_extra_attempts)

            if buyer_extra_attempts >= 2:
                print("Buyer has used all extra attempts.")

        seller_offer_before = seller["offer"]
        seller_decision(buyer, seller)

        if seller["offer"] == seller["min_price"]:
            seller_limit_reached = True

        negotiation_history.append({
            "round": round_number,
            "buyer_offer": buyer["offer"],
            "seller_offer": seller["offer"]
        })

        deal_price = check_deal(buyer, seller)

        if deal_price:
            negotiation_status = "success"
            break

        if buyer_limit_reached and seller["offer"] < seller_offer_before:
            seller_extra_attempts += 1

            if seller_extra_attempts >= 2:
                print("Seller has used all extra attempts.")

        if buyer_extra_attempts >= 2 or seller_extra_attempts >= 2:
            negotiation_status = "failed"
            print("Negotiation failed: Extra attempts exhausted.")
            break

        if (buyer["offer"] == buyer["max_price"]
            and seller["offer"] == seller["min_price"]
            and buyer["offer"] < seller["offer"]):

            print("Negotiation failed!")
            negotiation_status = "failed"
            break

        round_number += 1


    # Check maximum rounds

    if negotiation_status == "ongoing" and round_number > 20:
        negotiation_status = "failed"
        print("Negotiation failed: Maximum rounds reached.")


    # Display negotiation history

    print("\nNegotiation History:")

    for record in negotiation_history:
        print(record)

    print("Total Rounds:", round_number)
    print("Negotiation Status:", negotiation_status)


    # Display final result

    if negotiation_status == "success":
        print("\nDeal reached!")
        print("Deal Price:", deal_price)

    elif negotiation_status == "failed":
        print("\nNegotiation failed!")

    else:
        print("\nNegotiation is still ongoing.")

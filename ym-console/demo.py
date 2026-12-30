"""Small recreation of the paper trading comparison, using integer cents."""
prices = [10000, 10200, 9800, 10500, 10700]
starting_cash = 100000
fee = 50

def simulate(orders):
    cash, shares = starting_cash, 0
    for day, price in enumerate(prices):
        quantity = orders.get(day, 0)
        cash -= quantity * price + (fee if quantity else 0)
        shares += quantity
        if cash < 0 or shares < 0:
            raise ValueError("This simulation allows neither borrowing nor short sales")
    return cash + shares * prices[-1]

for label, orders in [("Buy and hold", {0: 9}), ("Exit and reenter", {0: 9, 1: -9, 2: 9})]:
    value = simulate(orders)
    print(f"{label}: ${value/100:.2f} ({value/starting_cash-1:+.2%})")

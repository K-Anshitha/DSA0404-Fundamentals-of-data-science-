prices = [100, 200, 150]
quantity = [2, 1, 3]

subtotal = sum(p*q for p, q in zip(prices, quantity))

discount = subtotal * 10 / 100
amount = subtotal - discount

tax = amount * 5 / 100
total = amount + tax

print("Total Cost:", total)

prices = [2, 6, 3.5, 45, 19.2, 4.1]
total = 0
expensive = 0
for price in prices:
    print("Price", price)
    total = total + price
    if price > 10:
        expensive += 1
average = total/len(prices)
print("Total", total)
print("Average", average)
print("Prices above 10", expensive)
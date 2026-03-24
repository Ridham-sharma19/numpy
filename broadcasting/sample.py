#problem statement: You have a list of prices for different products, and you want to apply a discount to each price.

# prices = [100, 200, 300, 400, 500]

# discount = 10

# final_price=[]
# for price in prices:
#     discounted_price = price - (price * discount / 100)
#     final_price.append(discounted_price)
# print("Final prices after discount:", final_price)

# Using NumPy for broadcasting
import numpy as np
prices = np.array([100, 200, 300, 400, 500])
discount = 10
final_prices = prices - (prices * discount / 100)
print("Final prices after discount:", final_prices)
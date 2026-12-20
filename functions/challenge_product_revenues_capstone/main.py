
# List of products, their prices, and the quantities sold
products = ["Bread", "Apples", "Oranges", "Bananas"]
prices = [0.50, 1.20, 2.50, 2.00]
quantities_sold = [150, 200, 100, 50]

# Example of expected output line (do not remove):
#print(f"{revenue[0]} has total revenue of ${revenue[1]}")

def calculate_revenue(prices, quantities_sold):
    t = []
    for i in range(len(prices)):
        t.append(prices[i] * quantities_sold[i])
    return t

revenue = list(calculate_revenue(prices, quantities_sold))
revenue_per_product = list(zip(products, revenue))

def formatted_output(revenues):
    t = sorted(revenues)
    for i in range(len(t)):
        print(f"{t[i][0]} has total revenue of ${t[i][1]}")

formatted_output(revenue_per_product)


    
    
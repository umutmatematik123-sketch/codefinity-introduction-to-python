prices = [29.99, 45.50, 12.75, 38.20]
for i in range(len(prices)):
    original_price=prices[i]
    if i==0:
        new_price = original_price * (0.9)
        print(f"Updated price for item {i}: ${new_price:.2f}")
    elif i ==1:
        new_price = original_price * (0.8)
        print(f"Updated price for item {i}: ${new_price:.2f}")
    elif i==2:
        new_price = original_price * (0.85)
        print(f"Updated price for item {i}: ${new_price:.2f}")
    else:
        new_price = original_price * (0.95)
        print(f"Updated price for item {i}: ${new_price:.2f}")
    prices[i]=new_price
        
        
    
    

    
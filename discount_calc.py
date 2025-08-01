def  calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        new_price = price/100* discount_percent
        return new_price
    else: 
        return price  
    

   
p = float(input("enter the price: ")) 
d = float(input("enter the discount percent: "))  
print(calculate_discount(p, d))   
   
    
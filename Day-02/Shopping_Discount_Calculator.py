# Shopping Discount Calculator:

item_price = 500
discount = 15 
total_discount_percentage = item_price * discount / 100
total_discount_price = item_price -  total_discount_percentage
final_discount = round(total_discount_price, 2)
print(f"You have to pay:  ₹ {final_discount}")
print(f"You saved: ₹ {total_discount_percentage}")
item_price = 500                                            
discount = 15                                                 
discount_amount = item_price * discount / 100                
final_price = item_price - discount_amount                   
final_pay = round(final_price, 2)                            
final_saved = round(discount_amount, 2)                     
print(f"You have to pay: ₹ {final_pay}")                 
print(f"You saved: ₹ {final_saved}")    

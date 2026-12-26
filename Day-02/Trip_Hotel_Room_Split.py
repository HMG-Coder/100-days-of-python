# Trip Hotel Room Split:
room_rent = float(input("Enter Your Room rent: ₹ "))
hotel_tax = int(input("Enter your hotel tax: 5, 10, 15, 20: "))
friend_share = int(input("How many people you have? "))
gst_percent = hotel_tax / 100
total_tax = room_rent * gst_percent
total_rent = room_rent + total_tax
friend_pay = total_rent / friend_share
final_rent = round(friend_pay, 2)
print(f"Everyone has to pay: ₹ {final_rent} ") 
room_rent = float(input("Enter Your Room rent: ₹ "))            
hotel_tax = int(input("Enter your hotel tax: 5, 10, 15, 20: ")) 
friend_share = int(input("How many people do you have? "))        
gst_percent = hotel_tax / 100                                  
total_tax = room_rent * gst_percent                             
total_rent = room_rent + total_tax                              
friend_pay = total_rent / friend_share                         
final_rent = round(friend_pay, 2)                               
print(f"Everyone has to pay: ₹ {final_rent} ")                  

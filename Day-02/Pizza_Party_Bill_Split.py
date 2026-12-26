# Pizza Party Bill Split:
pizza_bill = float(input("Enter your pizza bill: ₹ "))
gst = int(input("Enter gst charges: 5, 10, 12: "))
friends = int(input("How many people are there? "))
gst_percentage = gst / 100
extra_gst = pizza_bill * gst_percentage
pizza_bill_gst_bill_total = pizza_bill + extra_gst
people_split = pizza_bill_gst_bill_total / friends
final_payment = round(people_split, 2)
print(f"Everyone has to pay: ₹ {final_payment}")
pizza_bill = float(input("Enter your pizza bill: ₹ "))         
gst = int(input("Enter gst charges: 5, 10, 12: "))             
friends = int(input("How many people are there? "))        
gst_percentage = gst / 100                                      
extra_gst = pizza_bill * gst_percentage                         
pizza_bill_gst_bill_total = pizza_bill + extra_gst           
people_split = pizza_bill_gst_bill_total / friends              
final_payment = round(people_split, 2)                        
print(f"Everyone has to pay: ₹ {final_payment}")   

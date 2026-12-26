# Outstation Cab Fare Split:

cab_fare = float(input("Enter you cab fare: ₹ "))
extra_charges = int(input("Enter cab extra charges: 10, 12, 15: "))
people_travel = int(input("How many people are travelling? "))
extra_changes_percentage = extra_charges / 100
extra_payment = cab_fare * extra_changes_percentage
total_charges = cab_fare + extra_payment
each_person_pay = total_charges / people_travel
final_total = round(each_person_pay, 2)
print(f"Each person have to pay: ₹ {final_total}")
cab_fare = float(input("Enter your cab fare: ₹ "))              
extra_charges = int(input("Enter cab extra charges: 10, 12, 15: ")) 
people_travel = int(input("How many people are travelling? "))  
extra_changes_percentage = extra_charges / 100                
extra_payment = cab_fare * extra_changes_percentage             
total_charges = cab_fare + extra_payment                      
each_person_pay = total_charges / people_travel                 
final_total = round(each_person_pay, 2)                         
print(f"Each person have to pay: ₹ {final_total}")  

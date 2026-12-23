# Tip Calculator:
print("Welcome to the tip calculator!")
bill = float(input("Enter Your total bill: ₹ ")) 
tip = int(input("Tip you would like to give? 10, 12 or 15: ")) # tip is in percent
bill_split = int(input("Enter a number of people to split a bill? "))
tip_amount = bill * tip / 100
total_bill = bill + tip_amount
total_bill_split = total_bill / bill_split
final_bill = round(total_bill_split, 2)
print(f"Each person should pay: ₹ {final_bill}")

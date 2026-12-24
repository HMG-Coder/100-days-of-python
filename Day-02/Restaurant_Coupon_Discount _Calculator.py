# Restaurant Coupon Discount Calculator:

total_bill = float(input("Enter Your bill ₹ "))
coupon_code = (input("Enter your coupon code: COUP100, COUP200,  COUP350 : "))
coupon_number1 = coupon_code[-3]
coupon_number2 = coupon_code[-2]
coupon_number3 = coupon_code[-1]
coupon_discount = int(coupon_number1 + coupon_number2 + coupon_number3)
after_discount = total_bill - coupon_discount
final_bill = round(after_discount, 2)
print(f"Congratulations 🥳 your coupon code is applied,\nYour final Total is: ₹ {final_bill}")

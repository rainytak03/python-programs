print("Welcome to the tip calculator!")
bill = float(input("What is the total bill? $ "))
tip = int(input("how much tip ould you like to give? 12, 10, or 15? "))
people = int(input("how many people will split the bill? "))
tip_as_percent = tip/ 100
total_tip_amount = bill * tip_as_percent 
total_bill = bill + total_tip_amount
bill_per_person = total_bill / people
final_amount = round(bill_per_person, 2)
print(f"Each person should pay: ${final_amount}")
#inside a f-string, varibles must be inside curly braces {}, not paranthesis()
# it can't be (final_amount) it should be {final_amount}
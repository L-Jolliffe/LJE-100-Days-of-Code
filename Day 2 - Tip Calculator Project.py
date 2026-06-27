print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? £"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
people = int(input("How many people to split the bill? "))
tip_percentage = float((tip / 100) + 1)

total_per_person = (float(bill) / float(people)) * float(tip_percentage)
final_amount = round(total_per_person, 2)
print(f"Each person should pay £{final_amount:.2f}")

# The :.2f in the f-string below takes the provided float and shows it to 2 decimal places
#print(f"Each person should pay £{total_per_person:.2f}")



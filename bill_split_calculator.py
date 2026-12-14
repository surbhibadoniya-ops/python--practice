print("Bill Split Calculator")
try:
  bill_amount = float(input("Enter the Bill Amount: $"))
  tip_percentage = float(input("Enetr Tip Percentage (e.g. 10, 15, 20): "))
  num_people = int(input("How many people are splitting the Bill? "))
  if num_people <= 0:
    print("Error: Number of people must be at least 1.")
  else:
    tip_amount = (tip_percentage / 100) * bill_amount
    total_amount = bill_amount + tip_amount
    amount_per_person = (total_amount / num_people)
    print(f"Total(including tip): ${total_amount}")
    print(f"Each person pays: ${amount_per_person:.2f}")
except ValueError:
  print("Invalid input! please enter numbers only.")

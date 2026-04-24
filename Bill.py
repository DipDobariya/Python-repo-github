hamburgerP = 25
friesP = 50
drinkP = 20

print("Welcome")
hamburger = int(input("How many hamburgers you want? "))
fries = int(input("How many fries you want? "))
drink = int(input("How many drinks you want? "))

total = (hamburger * hamburgerP) + (fries * friesP) + (drink * drinkP)

print("\n----------------Your Bill----------------")
print("Item         Qty      Price     Total")
print(f"Hamburgers   {hamburger}   X   Rs.{hamburgerP}   = Rs.{hamburger * hamburgerP}")
print(f"Fries        {fries}   X   Rs.{friesP}   = Rs.{fries * friesP}")
print(f"Drinks       {drink}   X   Rs.{drinkP}   = Rs.{drink * drinkP}")

print(f"\nTotal Cost: Rs.{total}")
print("\n------------Enjoy Your Meal------------")
Paid_Amount = int(input("Enter the amount paid: Rs. "))
if Paid_Amount == total:
        print(f"Payment successful. THANK YOU! VISIT AGAIN.")
elif Paid_Amount > total:
    Change = Paid_Amount - total
    print(f"Payment successful. Your change: Rs. {Change}")
else:
    Due = total - Paid_Amount
    print(f"Insufficient payment! Rs. {Due} still pending.")



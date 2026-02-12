print("GOOD DAY - You're Welcome")
print("This is our menue")
def menue():
        print("Rice and stew","chicken","fried_rice","milky_Doughnut")
menue()
food = input("select the food in the menue: ")
print("rice and stew --> 1 ,chicken --> 2, fried rice --> 3, milky doughnut --> 4")

Chicken_Republic =int(input("WHat do you want to order: "))
try:
match Chicken_Republic :
    case 1 :
      print("Your bill is $15")
    case 2:
        print("Your bill is $10")
    case 3:
        print("your bill is $9")
    case 4:
        print("Your bill is $11")
        
    case __:
        print(" invalid number")
catch (e[Exec])
account_balanace = 3290
choice  = input(" what is your payment method \n Transfer or Cypto currency: ")

if choice == "Transfer" or choice  == "Cypto currency" :
    amount = int(input("Enter your amount: "))
    if amount < 0 : 
        print("invalid input")
    pin = int(input("Enter your pin: "))
    if pin == 3243:
        print(" Approved")
        print("\n Congratulation \n Thanks for shoping with us")
else:
        print(" Access denied")
    
import random
dice = random.randint(1,6)
dice_landing = int(input("Roll the dice 1=yes anything else=no : "))
if dice_landing == 1:
    print("Your dice landed on ",dice, "And thank you for using our dice simulator.")
else:
    print("Thank you for using our dice simulator.")
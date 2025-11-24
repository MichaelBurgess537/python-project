print("Welcome to my Python program!")
try:
    #input asks users weight
    status = float(input("How much do you weigh (in pounds)?"))
    #converts weight in pounds to kilos
    weight_in_kilos = status * 0.453592
    #shows weight in kilos
    print(f"your weight in kilos is {weight_in_kilos}")
    #shows error message incase of non float
except ValueError: 
    print("enter a valid number buddy")
    exit()

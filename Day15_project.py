coffees={
    "espresso": [50,18,0],
    "latte": [200,24,150],
    "cappuccino":[250,24,100],
}
resources=[300,100,200,0]
coins={
    "penny":0.01,
    "dime":0.10,
    "nickel":0.05,
    "quarter":0.25,
}
price1=1.50
price2=2.50
price3=3.00
def calc(price):
    a=int(input("How many quarters do you have?"))
    b=int(input("How many dimes do you have?"))
    c=int(input("How many nickels do you have?"))
    d=int(input("How many pennies do you have?"))
    total=a*0.25+b*0.1+c*0.05+d*0.01
    if total<price:
        print("Sorry, you don't have enough money")
    if total==price:
        print(f"enjoy your coffee take it")
        resources[3]+=price
    if total>price:
        change=total-price
        print(f"Enjoy your coffee and take your change:{round(change,3)}$")
        resources[3]+=price
end=False
while end==False:
    check=input("Do you want to check resources? (y/n)")
    if check == "y":
        print(f"you have left water:{resources[0]}ml, coffee:{resources[1]}g, milk:{resources[2]}ml, coins:{resources[3]}$")
    choice1=input("What would you like?(espresso, latte, cappuccino):")
    if choice1 == "espresso":
        if resources[0]>=coffees["espresso"][0] and resources[1]>=coffees["espresso"][1] and resources[2]>=coffees["espresso"][2]:
            calc(price1)
            a=0
            for val in coffees[choice1]:
                resources[a]-=val
                a += 1
        else:
            print("sorry, you don't have enough sources")
    if choice1 == "latte":
        if resources[0] >= coffees["latte"][0] and resources[1] >= coffees["latte"][1] and resources[2] >= coffees["latte"][2]:
            calc(price2)
            a=0
            for val in coffees[choice1]:
                resources[a]-=val
                a += 1
        else:
            print("sorry, you don't have enough sources")
    if choice1 == "cappuccino":
        if resources[0] >= coffees["cappuccino"][0] and resources[1] >= coffees["cappuccino"][1] and resources[2] >= coffees["cappuccino"][2]:
            calc(price3)
            a=0
            for val in coffees[choice1]:
                resources[a]-=val
                a += 1
        else:
            print("sorry, you don't have enough sources")
    print(f"you have left water:{resources[0]}ml, coffee:{resources[1]}g, milk:{resources[2]}ml, coins:{resources[3]}$")
    rep=input("Do you want to repeat? (y/n)")
    if rep == "y":
        end=False
    if rep == "n":
        end=True

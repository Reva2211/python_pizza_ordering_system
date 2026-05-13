print("----Welcome to Pizza Corner----")
small_pizza=100
medium_pizza=200
large_pizza=300
pepperoni_for_small_pizza=50
pepperoni_for_medium_pizza=100
pepperoni_for_large_pizza=150
extra_cheese=50
amount=0
pizza=input("What pizza do you want?")
pepperoni1=input("do you need pepperoni?yes/no")
if pepperoni1=="yes":
    pepperoni=input("What pepperoni do you want?")
cheese = input("do you need extra cheese?yes/no")
if pizza=="small_pizza":
    amount=small_pizza
    print(f"The pizza is small and the amount of pizza is {amount}")
    if pepperoni=="pepperoni_for_small_pizza":
        amount+=pepperoni_for_small_pizza
        print(f"the total amount of small pizza with pepperoni is {amount}")
    if cheese=="yes":
        amount+=extra_cheese
        print(f"the total amount of pizza with pepperoni and cheese is {amount}")
elif pizza=="medium_pizza":
    amount=medium_pizza
    print(f"The pizza is medium and the amount of pizza is {amount}")
    if pepperoni=="pepperoni_for_medium_pizza":
        amount+=pepperoni_for_medium_pizza
        print(f"the total amount of pizza with pepperoni is {amount}")
    if cheese=="yes":
        amount+=extra_cheese
        print(f"the total amount of pizza with pepperoni and cheese is {amount}")
elif pizza=="large_pizza":
    amount=large_pizza
    print(f"The pizza is large and the amount of pizza is {amount}")
    if pepperoni=="pepperoni_for_large_pizza":
        amount+=pepperoni_for_large_pizza
        print(f"the total amount of pizza with pepperoni is {amount}")
    if cheese=="yes":
        amount+=extra_cheese
        print(f"the total amount of pizza with pepperoni and cheese is {amount}")
else:
    print("welcome again!")


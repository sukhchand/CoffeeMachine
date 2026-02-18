from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

is_on = True
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()
menu = Menu()
while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ")

    if choice == "off":
        is_on = False
    elif choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        if menu.find_drinks(choice):
            drinks = menu.find_drinks(choice)
            if coffee_maker.is_resource_available(drinks):
                if money_machine.make_payment(drinks.cost):
                    coffee_maker.make_coffee(drinks)


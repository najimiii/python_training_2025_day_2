from controller.rates import Rates
from views.view import menu_view


class Menu:
    def __init__(self):
        self.rates = Rates()

    def menu(self):
        while True:
            menu_view()
            option = input("Option: ").strip()

            if option == "1":
                self.rates.display_rates()

            elif option == "2":
                try:
                    source_currency = input(
                        "Source Currency: ").upper().strip()
                    target_currency = input(
                        "Target Currency: ").upper().strip()
                    amount = float(input("Amount: "))
                    if amount < 0:
                        print("Amount cannot be negative.")
                    else:
                        self.rates.convert_rates(
                            source_currency, target_currency, amount)
                except Exception:
                    print("Invalid Input. Please enter a valid currency and amount.")
            else:
                break

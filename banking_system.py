#Simple Banking system

import os
import time


def options():
    print("1 - Show my funds")
    print("2 - Deposit")
    print("3 - Withdrawal")
    print("4 - Close deposit")
    print("5 - Exit")


def deposit_options():
    print("< 3 months - 0.5%")
    print("3 - 5 months - 2%")
    print("6 - 12 months - 4% ")
    print("> 12 months - 5% ")

means = 2390.70

deposit = 0

while True:
    options()
    time.sleep(3)
    os.system('cls')

    option = input("\n----> ").strip()

    if option == '1':
        print(f"{means}$")
        print(f"Freezed funds - {deposit}$")
        time.sleep(3)
        os.system('cls')

    elif option == '2':
        deposit_options()
        try:
            months = int(input("Put number of months: "))

            if months <= 0:
                print("Invalid")
            

            else:

                if months < 3:
                    deposit_ratio = 1.005

                elif 3 <= months <= 5:
                    deposit_ratio = 1.02

                elif 6 <= months <= 12:
                    deposit_ratio = 1.04

                elif months > 12:
                    deposit_ratio = 1.05


                fee = float(input("Fee: "))

                if fee <= 0:
                    print("Invalid")
                
                else:

                    if fee > means:
                        print("Insufficient funds")

                    else:
                        print(f"{fee}$ ----> {round(fee * deposit_ratio,2)}$ ----> {means + (round(fee * deposit_ratio,2))}")

                        deposit += round(fee * deposit_ratio,2)

                        means -= fee


        except ValueError:
            print("Invalid input")

        

        time.sleep(3)
        os.system('cls')
    
    elif option == '3':
        try:
            withdrawal = round(float(input("Withdrawal: ")),2)

            if withdrawal <= 0:
                print("Invalid")

            else:

                if withdrawal > means:
                    print("Insufficient funds")

                else:
                    print(f"Funds left - {means - withdrawal}")
                    means -= withdrawal

        except ValueError:
            print("Invalid input")

        time.sleep(3)
        os.system('cls')

    elif option == '4':
        if deposit == 0:
            print("You don't have the deposit")

        else:
            means += deposit

            deposit = 0
            print("Success")

        time.sleep(3)
        os.system('cls')

    elif option == '5':
        print("See you later.")
        time.sleep(3)
        os.system('cls')
        break

    else:
        print("Invalid option")
        time.sleep(3)
        os.system('cls')

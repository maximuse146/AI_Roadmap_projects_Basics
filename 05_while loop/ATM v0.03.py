#Пишемо програму-банкомат v0.03
print("---ВАС ВІТАЄ БАНКОМАТ---")
balance = 1000
while True:
    choice = int(input("1. Перевірка баланса\n2. Зняття коштів\n3. Вихід\n"))
    if choice == 1:
        print(balance)
        input("'Enter' - повернутись до головного меню.")
    elif choice == 2:
        withdrawal = int(input("Введіть суму яку хочете зняти: "))
        if withdrawal < balance:
            balance -= withdrawal
            print(f"Вітаю, гроші зняті. \nПоточний баланс: {balance}")
        else:
            print(f"Ви не можете зняти більше ніж {balance}")
        input("'Enter' - повернутись до головного меню.")
    elif choice == 3:
        print("Завершення програми...")
        break
print("Програма завершена! Дякую за користування нашим ---БАНКОМАТОМ---")
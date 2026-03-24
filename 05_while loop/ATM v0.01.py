#Пишемо програму-банкомат v0.01
print("---ВАС ВІТАЄ БАНКОМАТ---")
balance = 1000
while True:
    choice = int(input("1. Перевірка баланса\n2. Зняття коштів\n3. Вихід\n"))
    if choice == 1:
        print(balance)
        choice2 = int(input("Натисніть '0' щоб повернутись до головного меню."))
        if choice2 == 0:
            break
    elif choice == 2:
        withdrawal = int(input("Введіть суму яку хочете зняти: "))
        balance -= withdrawal
        print(f"Вітаю, гроші зняті. Ваш поточний баланс складає: {balance}")
        choice3 = int(input("Натисніть '0' щоб повернутись до головного меню."))
        if choice3 == 0:
            break
    elif choice == 3:
        print("Завершення програми...")
        break
print("Програма завершена! Дякую за користування нашим ---БАНКОМАТОМ---")
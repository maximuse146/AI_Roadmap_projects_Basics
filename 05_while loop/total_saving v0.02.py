# Створюємо програму що рахує накопичення v0.02
total_saving = 0
print(f"Вітаю, ця програма рахуватиме для вас ваші заощадження. \nВаш поточний баланс складає: {total_saving}")
limit_amount = int(input("Введіть суму яку хочете накопичити:"))
while total_saving < limit_amount:
    deposit = int(input("Введіть суму яку ми зараз відкладемо: "))
    total_saving += deposit
    print(f"Ваш баланс: {total_saving}")
print(f"Ви накопичили {limit_amount}")
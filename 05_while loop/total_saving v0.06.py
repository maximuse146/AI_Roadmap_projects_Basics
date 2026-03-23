# Створюємо програму що рахує накопичення v0.06

total_saving = 0
print(f"Вітаю, ця програма рахуватиме для вас ваші заощадження. \nВаш поточний баланс складає: {total_saving}")
limit_amount = int(input("Введіть суму яку хочете накопичити:"))
print(f"Добре, ви вказали що хочете накопичити: {limit_amount}")

while total_saving < limit_amount:
    deposit = int(input("Введіть суму яку ми зараз відкладемо: "))
    while deposit <= 0:
        deposit = int(input("Упс, ви ввели від'ємне значення:(\nЩе раз вкажіть суму, тільки на цей раз правильно: "))
    total_saving += deposit
    print(f"Ваш баланс: {total_saving}")
print(f"Вітаю, винакопичили необхідну суму {limit_amount}")

if total_saving > limit_amount:
    extra_cash = abs(limit_amount - total_saving)
    print(f"Ви також перевищили суму заощадженнь на: {extra_cash}")
    print(f"Таким чином ваші заощадження разом складають: {total_saving}")
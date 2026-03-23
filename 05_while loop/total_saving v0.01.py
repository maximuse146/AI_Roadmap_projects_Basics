# Створюємо програму що рахує накопичення v0.01
total_saving = 0
while total_saving < 100:
    deposit = int(input("Введіть суму яку відкладаєте: "))
    total_saving += deposit
    print(f"Ваш баланс: {total_saving}")
print("Винакопичили 100")
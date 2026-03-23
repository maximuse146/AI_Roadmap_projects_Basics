#калькулятор знижки v0.02
article = input("Назва товара: ")
price = float(input("Ціна товара: "))
discount = int(input("Відсоток знижки: "))

discount_amt = price/100*discount
total = price - discount_amt

print(f"Сума знижки складає: {discount_amt} гривень")
print(f"Загальна сума до сплати: {total} гривень")
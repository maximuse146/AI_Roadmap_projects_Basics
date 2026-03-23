#калькулятор знижки v0.03
article = input("Назва товара: ")    #вписуємо назву товара
price = float(input("Ціна на товар: "))    #вписуємо ціну товара
discount = int(input("Відсоток знижки: "))    #вписуємо відсоток знижки на товар

discount_amount = price/100*discount    #обчислюємо суму знижки
price_total = price-discount_amount #обчислюємо загальну суму до сплати

print(f"Знижка складає: {discount_amount}") #виводимо суму знижки
print(f"Сума до сплати: {price_total}") #виводимо загальну суму до сплати

#калькулятор знижки v0.01
tovar = input ("Введіть назву товара: ")
price = float (input("Вкажіть ціну товара: "))
sale = int (input("Вкажіть відсоток знижки: "))
discont = price/100*sale
total= price - discont
print(f"Ваша знижка на {tovar} становить: {discont} гривень")
print (f"До спдати:  {total} гривень")
#пишеми вправу на elif по оцінці особистих знань v0.03

knowledge_assesment = int(input("Оцініть свої знання від 1 до 100: "))
if 90 >= knowledge_assesment <= 100:
    print("Senior")
elif 70 >= knowledge_assesment < 90:
    print("Middle")
elif 50 >= knowledge_assesment < 70:
    print("Junior")
elif knowledge_assesment < 50:
    print("Trainee")
else:
    print("Помилкове введення")
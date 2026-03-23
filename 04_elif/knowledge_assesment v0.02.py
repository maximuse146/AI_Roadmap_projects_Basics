#пишеми вправу на elif по оцінці особистих знань v0.02

knowledge_assesment = int(input("Оцініть свої знання від 1 до 100: "))
if knowledge_assesment >= 90:
    print("Senior")
elif knowledge_assesment >= 70 < 89:
    print("Middle")
elif knowledge_assesment >= 50<69:
    print("Junior")
elif knowledge_assesment < 50:
    print("Trainee")
else:
    print("Помилкове введення")
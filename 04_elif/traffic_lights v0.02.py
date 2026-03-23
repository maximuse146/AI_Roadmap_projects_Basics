#програма на виконання умов elif v0.02
traffic_lights = input("Який колір зараз на світлофорі?: ")
if traffic_lights == "зелений":
    print("Можете йти!")
elif traffic_lights == "жовтий":
    print("Приготуйся...")
elif traffic_lights == "червоний":
    print("Стій!!")
else:
    print("Такого кольору немає у світлофора")
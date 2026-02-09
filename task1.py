print("Что надеть?")
temperature = input("Температура выше 20 и ниже 30 градусов")
if temperature == "True":
    is_rainy = input("Есть ли осадки?")
    if is_rainy == "False":
        print("Футболка и шорты")
    elif is_rainy == "True":
        print("Футболка, шорты и дождевик")

elif temperature == "False":
    temperature = input("Температура выше 0 градусов ")
    if temperature == "False":
        print("Пуховик")
    elif temperature == "True":
        is_rainy = input("Есть ли осадки?")
        if is_rainy == "False":
            print("Пальто")
        elif is_rainy == "True":
            is_raining_heavily = input("Сильные осадки?")
            if is_raining_heavily == "False":
                print("Пальто и дождевик")
            elif is_raining_heavily == "True":
                print("Пальто,резиновые сапоги,зонт")
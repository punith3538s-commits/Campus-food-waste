def check_food_safety(food_name, hours, temperature, condition):

    print("\n========== FOOD SAFETY REPORT ==========")

    print("Food:", food_name)
    print("Hours since preparation:", hours)
    print("Storage temperature:", temperature, "°C")
    print("Food condition:", condition)

    if condition.lower() != "fresh":
        print("Result: NOT SUITABLE FOR DONATION")

    elif hours > 2:
        print("Result: NEEDS FOOD SAFETY REVIEW")

    elif temperature > 5:
        print("Result: NEEDS FOOD SAFETY REVIEW")

    else:
        print("Result: POTENTIALLY SUITABLE")
        print("Final approval requires food safety verification.")

    print("========================================")


food = input("Enter food name: ")
hours = float(input("Hours since preparation: "))
temperature = float(input("Storage temperature in Celsius: "))
condition = input("Food condition (Fresh/Spoiled): ")

check_food_safety(food, hours, temperature, condition)
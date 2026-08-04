for number in range(10, 101):
    if number % 2 == 0 and number % 5 == 0:
        print("2와 5의 배수입니다")
    elif number % 2 == 0:
        print("2의 배수입니다")
    elif number % 5 == 0:
        print("5의 배수입니다")
    else:
        print(number)

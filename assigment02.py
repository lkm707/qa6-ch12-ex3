for number in range(100, 0, -1):
    clap_count = 0

    for digit in str(number):
        if digit in "369":
            clap_count += 1

    if clap_count > 0:
        print("짝" * clap_count)
    else:
        print(number)

def main():
    print("Whatchu wanna do today \n 1. add \n 2. subtract \n 3. multiply \n 4. divide \n")
    option = int(input("Select option with number 1 - 4: "))
    return option


def add(number1, number2):
    calc = number1 + number2

    return calc


# ----
def sub(number1, number2):
    calc = number1 - number2

    return calc


# ----
def mult(number1, number2):
    calc = number1 * number2

    return calc


# -----
def div(number1, number2):
    calc = number1 / number2

    return calc


# -----


selected = main()
number1 = int(input("Give me the first number: "))
number2 = int(input("Give me the second number: "))

if selected == 1:
    print(add(number1, number2))
elif selected == 2:
    print(sub(number1, number2))
elif selected == 3:
    print(mult(number1, number2))
elif selected == 4:
    print(div(number1, number2))
else:
    print("Please enter a valid number!")
    main()





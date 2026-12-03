# Number guessing game

secret_num = 14
hearts = 5

print("Hello Fella, this is the number guessing game, try your best and good fun :D")

while hearts > 0:
    print(f"\nRemaining lives: {hearts}")
    user_input_num = int(input("Type your guess: "))
    number = user_input_num

    if number == secret_num:
        if hearts == 5:
            print("Wow, what a fast guess champ, your input is correct :D")
            print(f"\nRemaining lives: {hearts}")
            hearts = hearts - 10
        else:
            print("Correct :D")
            print(f"\nRemaining lives: {hearts}")
            hearts = hearts - 10

    elif number > secret_num:
        print(f"Hint: Your number is smaller than {number}")
        hearts = hearts - 1


    else:
        print(f"Hint: Your number is bigger than {number}")
        hearts = hearts - 1

if hearts == 0:
    print("\n\n Oh no, you lost... ")

else:
    print("\n\n Yess, VICTORY :D ")
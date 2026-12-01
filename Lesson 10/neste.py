lower = int(input("Give me the the first num of range: "))
upper = int(input("Give me the last number of range: "))
numbers = 0
for i in range(lower, upper + 1): 
    if i > 1:
        for num in range(2, i):
            if i % num == 0:
                break
            else:
                print(i)

    else:
        print("hi")

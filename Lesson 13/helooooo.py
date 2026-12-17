print("Cube or so...")
print("")


def calccube(num):
    return num * num * num


def checkifcube(num):
    if num % 3 == 0:
        return calccube(num)
    else:
        return False

print(checkifcube(4))
print(checkifcube(18))
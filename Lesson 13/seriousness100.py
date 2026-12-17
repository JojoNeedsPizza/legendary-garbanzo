# factorials is example 5! = 5x4x3x2x1

def factorial(i):
    if i == 0 or i == 1:
        return 1
    else:
        return factorial(i - 1) * i


print(f"The factorial of 5 is", factorial(5))
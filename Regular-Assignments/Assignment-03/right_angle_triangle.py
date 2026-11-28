def check_right_angled_triangle(a, b, c):
    largest = max(a, b, c)
    if largest == a:
        if b**2 + c**2 == a**2:
            return True
    elif largest == b:
        if a**2 + c**2 == b**2:
            return True
    else:
        if a**2 + b**2 == c**2:
            return True
    return False

a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if check_right_angled_triangle(a, b, c):
    print("It's a right angled triangle")
else:
    print("It's not a right angled triangle")

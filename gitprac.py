def prime(number):
    if number <=1:
        return False
    elif number <=3:
        return True
    else:
        for i in range(2,number):
            if number % i == 0:
                return False
            else:
                return True
number = int(input("Enter your number:-- "))
print(prime(number))
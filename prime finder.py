for num in range(2, 51):
    for divisor in range(2, num):
        if num % divisor == 0:
            break               # found a divisor, so not prime
    else:
        print(num, end=" ")     # inner loop never broke, so it's prime
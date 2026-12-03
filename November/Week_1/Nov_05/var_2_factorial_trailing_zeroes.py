def factorialTrailingZeroes():
    n = int(input('Enter the number: '))
    a = 0
    for i in range(1, 6):
        a += n // 5**i

    return a

print(factorialTrailingZeroes())
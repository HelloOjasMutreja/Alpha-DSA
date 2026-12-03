
def isPowerOfFour(n):

    while n % 4 == 0 and n > 0:
        if n == 4:
            return True
        else:
            n //= 4

    return n == 1


test = {1: True, 2: False, 3: False, 4: True, 5: False, 6: False, 8: False, 12: False, 16: True, 64: True, 1073741824: True, 0: False, -4: False}
for i in test:
    print(i, " ", test[i],"PASS" if isPowerOfFour(i) == test[i] else "FAIL")

# 4**0, 4**1, 4**2, 4**3
# 1, 4, 16, 64

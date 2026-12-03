def checkPerfectNumber(n):
    total = 0
    for i in range(1, n-1):
        if n % i == 0:
            total += i

    return True if total == n else False

tests = {
    6: True,
    28: True,
    496: True,
    8128: True,
    33550336: True,
    1: False,
    2: False,
    7: False,
    12: False,
    16: False,
    100000000: False
}

for n in tests:
    got = checkPerfectNumber(n)
    status = "PASS" if got == tests[n] else "FAIL"
    print(status, n, "expected: ", tests[n], "got: ", got)
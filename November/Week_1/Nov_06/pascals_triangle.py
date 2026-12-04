def pascalsTriangle(n):
    temp = [1]
    for i in range(1, n+1):
        a = [1] * i
        for x in range(1, i -1):
            a[x] = temp[x - 1] + temp[x]
        print(a)
        temp = a
    return

pascalsTriangle(10)
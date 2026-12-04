def pascalsTriangleII(k):
    n = k + 1
    temp = [1]
    for i in range(1, n+1):
        a = [1] * i
        for x in range(1, i -1):
            a[x] = temp[x - 1] + temp[x]
        if i == k: print(a)
        temp = a
    return

pascalsTriangleII(8)
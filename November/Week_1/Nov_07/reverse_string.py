def reverseString(s, i=0):
    n = len(s)
    if i >= n - 1 - i:
        return
    s[i], s[n - 1 - i] = s[n - 1 - i], s[i]
    reverseString(s, i + 1)

s = list("hello")
reverseString(s)
print(s)
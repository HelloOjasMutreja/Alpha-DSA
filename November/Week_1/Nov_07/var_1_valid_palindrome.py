def isPalindrome(s):
    filter = "".join(ch.lower() for ch in s if ch.isalnum())
    def helper(start , end):
        if start >= end:
            return True
        if filter[start] != filter[end]:
            return False
        return helper(start+1,end-1) 
    return helper(0 , len(filter)-1 )

print(isPalindrome("A man, a plan, a canal: Panama"))
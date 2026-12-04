def  check(s):
    for i in range(len(s)):
            if s[i]==s[len(s)-i-1]:
                return i
    else:
        return -1

x=check("abbabcb")

print(x)


    
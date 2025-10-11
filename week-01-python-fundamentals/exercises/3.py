def missing_char(str, n):
    if n in range(0,len(str)):
        x = list(str)
        x.pop(n)
        y = ''.join(x)
        return y
    
s = missing_char('Hello my name', 5)
print(s)
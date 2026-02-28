a=input('enter a string')
i=len(a)-1
reverse=''
while(i>=0):
    reverse += a[i]
    i-=1
print(reverse)
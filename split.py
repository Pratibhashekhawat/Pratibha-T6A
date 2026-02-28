l = ['p1.py','first.txt','13.py','tk.txt','tfk.com']

dict = {}

for i in l:
    a = i.split('.')
    
    if a[1] in dict:
        dict[a[1]].append(a[0])
    else:
        dict[a[1]] = [a[0]]   

print(dict)
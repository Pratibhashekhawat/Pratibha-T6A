l = [(2+3j), 12, 'program', 'Python', False]
dict = {}
for i in l:
    if type(i) == str:
        vowels = ''
        
        for j in i:
            if j in 'AEIOUaeiou':
                vowels += j
        dict[i] = vowels

print(dict)
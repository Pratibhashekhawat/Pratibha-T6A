income= int(input('income is: '))
if(income>500000):
    if(income<=1000000):
        print('tax is 20%')
    else:
        print('tax rate is 30%')
else:
    if(income >250000):
        print('5% tax')
    else:
        print('no tax')            
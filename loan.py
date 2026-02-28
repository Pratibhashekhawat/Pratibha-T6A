age = int(input('age :'))
income = int(input('income is :'))
cs = int(input('credit score is :'))
if(age>=21):
    if(income>25000):
        if(cs>=700):
            print('approved')
        else:
            print('not approved')
    else:
        print('not approved')
else:
    print('not approved')                
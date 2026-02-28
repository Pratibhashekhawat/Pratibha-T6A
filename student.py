marksM = int(input('marks maths'))
marksE = int(input('marks english'))
marksS = int(input('marks science'))
if(marksM>=40 and marksS>=40 and marksE>=40):
    if(((marksM+marksS+marksE)/3)>75):
        print ('distinction')
    else:
        print('pass')
else:
    print('fail')            
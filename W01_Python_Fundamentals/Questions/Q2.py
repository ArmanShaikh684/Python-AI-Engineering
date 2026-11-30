start = int(input('enter start : '))
stop = int(input('enter stop : '))
skip = int(input('enter skip : ' ))

if(start > stop or start >= skip or skip>= stop) :
    print('Invalid start or skip')
else :
    for i in range(start , stop):
        if( i == skip):
            continue
        else:
            print(i)
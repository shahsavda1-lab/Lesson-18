valid=False
while not valid:
    try:
        i=int(input('Enter a number: '))
        while i%2==0:
            print('Bye')
        valid=True
    except ValueError:
        print('invalid')
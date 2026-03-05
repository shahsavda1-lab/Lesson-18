try:
    number=int(input('Enter a number: '))
    print('the entered number is: ',number)
except ValueError as ex:
    print('exception: ',ex)
    
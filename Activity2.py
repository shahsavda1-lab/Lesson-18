try:
    num1,num2=eval(input('Enter two numbers, separated by comma: '))
    result=num1//num2
    print('result is:',result)
except ZeroDivisionError:
    print('Division by Zero is error')

except SyntaxError:
    print('Comma is missing. Enter numbers separated by comma like this 1,2')

except:
    print('Wrong input please try again')

else:
    print('No EXCEPTIONS')

finally:
    print('This will execute no matter what')
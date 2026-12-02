def my_div(num, denom):
    if denom != 0:
        ans = num/denom
        return ans
    else:
        raise ZeroDivisionError('denom cannot be zero')

def main():
    try:
        print('Entering try block')
        result = my_div(10, 5)
        print('division successful')
        print(result)
        print(result*2)
    except:
        print('Ut oh, math broke')

    print('Program ending...')

main()

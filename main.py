#Calculator
print('"Welcom to my Calculator"')

startOver = 'Y'

while(startOver == 'Y'):

    number1 = (float(input('please add your first number:  ')))
    number2 = (float(input('please add your second number:  ')))

    choice = input('please chose between +, -, /, * : ')            
        
    while(choice != '+' and choice != '-' and choice != '*' and choice != '/'):
        choice = input('Invalid answer please choose between +, -, /, * : ')
        
    result = ''

    if choice == '+': 
        result = number2 + number1
                
    elif choice == '-':
        result = number2 - number1
        
    elif choice == '*':
        result = number2 * number1
        
    elif choice == '/':
        if number1 == 0:
            result = 'NA'
        else:
            result = number2 / number1
        
    print(f'{number2} {choice} {number1} = {result}')

    startOver = input('Do you want to start again?(Y/N) : ')
    
print('Goodbye')    
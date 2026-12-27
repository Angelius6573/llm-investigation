try:
    user_input: float = float(input('Ingrese un número entre 0.0 y 1.0: '))

    if user_input >= 0.0 and user_input <= 1.0:
        if user_input >= 0.9:
            print('A')
        elif user_input >= 0.8:
            print('B')
        elif user_input >= 0.7:
            print('C')
        elif user_input >= 0.6:
            print('D')
        else:
            print('F')
    else:
        print('Error, ingrese un número entre 0.0 y 1.0')

except:
        exit()

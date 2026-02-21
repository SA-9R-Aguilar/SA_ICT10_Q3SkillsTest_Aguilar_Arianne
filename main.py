# Skills Test 3rd Quarter
from pyscript import display, document


def username_verification(e):
    document.getElementById('output').innerHTML = ' '

    username = document.getElementById('username').value
    username_length = len(username)

    if username_length == 0:
        display(f'Enter username.', target='output')
    elif username_length < 7:
        display(f'Username is too short. Needs at least {7 - username_length} more character/s.', target='output')
    else:
        return(True)


def password_verification(e):
    document.getElementById('output').innerHTML = ' '

    password = document.getElementById('password').value
    password_length = len(password)
    password_has_number = any(char.isdigit() for char in password)
    password_has_letter = any(char.isalpha() for char in password)

    if password_length == 0: 
        display(f'Enter password.', target='output')
    elif password_length < 10:
        display(f'Password is too short. Needs at least {10 - password_length} more character/s.', target='output')
    elif not password_has_letter:
        display(f'Password contains at least one letter.', target='output')
    elif not password_has_number:
        display(f'Password contains at least one number.', target='output')
    else:
        return(True)


def account_creation(e):
    document.getElementById('output').innerHTML = ' '

    if username_verification(e) == True and password_verification(e) == True:
        display(f'Account accessed. You may now enter.', target='output')
    else:
        display(f'Try again', target='output')
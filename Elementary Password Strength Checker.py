# An Elementary Password Strength Checking Tool

inst = ['1. Must contain at least one special character and one numerical character.', '2. Must contain at least one capitalized alphabet.', 
        '3. Must be at least 8 characters long.', '4.Include alphabets and numbers along with special characters.' ]

# Initialization: Small-Cap Mapping Devision
alpha_corre = {'q':'Q', 'w':'W', 'e':'E', 'r':'R', 't':'T', 'y':'Y', 'u':'U', 'i':'I', 'o':'O', 'p':'P', 'a':'A', 's':'S', 
               'd':'D', 'f':'F', 'g':'G', 'h':'H', 'j':'J', 'k':'K', 'l':'L', 'z':'Z', 'x':'X', 'c':'C', 'v':'V', 'b':'B',
                 'n':'N', 'm':'M'}
alpha_upper = ['Q', 'W', 'E', 'R', 'T', 'Y','U','I','O','P','A','S','D','F','G','H','J','K','L','Z','X','C','V','B','N','M']
alpha_lower = ['q', 'w', 'e', 'r', 't', 'y','u','i','o','p','a','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']
digits =['1','2','3', '4', '5', '6', '7', '8', '9', '0']

while True: 
    in_pass = input('Enter a password to continue: ')
    cap_pass = []
    for char in in_pass:
         if char in alpha_lower:
            cap_pass += alpha_corre[char]
         else:
            cap_pass += char

# Special Characters Lookover
    spl_chat = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '-', '_', '=', '+', '{', '}', '[', ']', '|', '\\', ':', ';', '"', "'", '<', '>', ',', '.', '?', '/', '`', '~']
    pass_str_int = 0
    for char in in_pass:
        if char in spl_chat:
            pass_str_int += 1

# Ensuring Capital Letters & Numbers
    cap_num = 0
    for char in cap_pass:
        if char in alpha_upper:
            cap_num += 1

    pass_str_intd = 0
    for char in in_pass:
        if char in digits:
            pass_str_intd += 1

    if cap_num >= 1 and pass_str_int >= 1 and pass_str_intd >= 1 and len(in_pass) >= 8:
        print('Password is strong.')
        break
    else:
        print('Password is weak.')
        print('Please follow the instructions below to create a strong password:')
        print('Follow the instructions below to create a strong password:')
    
        for x in inst:
            print(x)

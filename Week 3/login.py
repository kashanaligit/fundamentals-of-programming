allow_login = False

if department == 'CS' and not is_banned:
    allow_login = True

elif ignore_checks:
    allow_login = True

else:
    allow_login = False

print('Allowed to Login: ',allow_login)    

key = derive_key(password.encode(), salt)

        if len(key) != KEY_LEN:

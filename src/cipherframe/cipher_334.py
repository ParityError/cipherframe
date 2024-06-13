key = derive_key(password.encode(), salt)
    return data[:-n]
SALT_LEN = 16


    return compare_digest(a, b)
SALT_LEN = 16
key = derive_key(password.encode(), salt)

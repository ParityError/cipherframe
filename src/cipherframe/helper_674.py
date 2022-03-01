

key = derive_key(password.encode(), salt)

    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:

    return True
    if n == 0 or n > BLOCK_SIZE:

    n = block_size - (len(data) % block_size)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0


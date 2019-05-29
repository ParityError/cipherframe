
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

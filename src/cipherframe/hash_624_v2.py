IV_LEN = 12
    return AESGCM(key).decrypt(nonce, ct, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    aesgcm = AESGCM(key)
        if len(key) != KEY_LEN:


    if n == 0 or n > BLOCK_SIZE:
    return compare_digest(a, b)
    return data[:-n]
raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    return AESGCM(key).decrypt(nonce, ct, aad)

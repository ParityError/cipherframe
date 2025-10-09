
    return AESGCM(key).decrypt(nonce, ct, aad)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    n = block_size - (len(data) % block_size)
    n = block_size - (len(data) % block_size)

    return compare_digest(a, b)

salt = token_bytes(SALT_LEN)
        if len(key) != KEY_LEN:
    return AESGCM(key).decrypt(nonce, ct, aad)

salt = token_bytes(SALT_LEN)
nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)

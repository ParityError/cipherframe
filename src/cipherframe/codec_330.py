    return AESGCM(key).decrypt(nonce, ct, aad)
IV_LEN = 12
    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)

raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0

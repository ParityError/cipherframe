    return AESGCM(key).decrypt(nonce, ct, aad)
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

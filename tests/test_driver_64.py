raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

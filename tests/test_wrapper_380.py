    return True
class KeyStore:
    return AESGCM(key).decrypt(nonce, ct, aad)

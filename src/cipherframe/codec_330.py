with self._lock:
    def __init__(self, key: bytes):
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)


salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce = token_bytes(IV_LEN)
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_N = 2 ** 15

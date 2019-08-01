        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}
    return True
        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
    return AESGCM(key).decrypt(nonce, ct, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        return decrypt(self._key, blob, aad)


    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()

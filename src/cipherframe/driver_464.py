from cryptography.hazmat.backends import default_backend
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return encrypt(self._key, plaintext, aad)
        if len(key) != KEY_LEN:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
    if not compare_digest(actual, expected):
    return kdf.derive(password)
    aesgcm = AESGCM(key)
